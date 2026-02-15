"""
Search service for federated inventory search

This file contains the core logic for searching across multiple inventory systems.

Key Concepts:
1. FEDERATED SEARCH: Query multiple systems in parallel and combine results
2. ADAPTERS: Convert between our API format and external system formats
3. ASYNC/AWAIT: Run multiple searches at the same time (not one after another)

Think of this like a restaurant:
- You (user) place an order
- We send it to multiple kitchens (JIRA, Airtable) at the same time
- Each kitchen prepares the meal in parallel
- We collect all meals and present them together
- This is faster than sending to one kitchen, waiting, then the next

Without async/await: 100ms JIRA + 150ms Airtable = 250ms total
With async/await: max(100ms, 150ms) = 150ms total (huge speedup!)
"""
import asyncio
import time
import logging
from typing import List, Tuple, Dict, Any

from app.models.search import SearchQuery, InventoryResult, InventoryMatch, SiteStatus
from app.core.config import settings
from app.utils.mock_data import get_mock_results
from app.adapters.jira_adapter import JiraAdapter
from app.adapters.airtable_adapter import AirtableAdapter
from app.integrations.jira_service import JIRAService
from app.integrations.airtable_service import AirtableService

logger = logging.getLogger(__name__)


class SearchService:
    """
    Service for executing federated searches across inventory systems.
    
    This class orchestrates searches to multiple data sources (JIRA, Airtable)
    and combines the results. It's the "brain" of the search system.
    
    Features:
    - Parallel searching across multiple systems
    - Error handling (if one system fails, others still work)
    - Result aggregation and deduplication
    - Performance monitoring
    
    Usage:
        service = SearchService()
        results, site_status = await service.federated_search(query)
    """
    
    def __init__(self):
        """
        Initialize search service with adapters and external services.
        
        Adapters: Convert between our format and external system formats
        Services: Actually call the external APIs
        Sites: Configuration for each inventory system
        """
        # Initialize adapters for converting between formats
        # Adapters act like "translators" between our API and external systems
        self.jira_adapter = JiraAdapter(base_url=settings.JIRA_API_URL)
        self.airtable_adapter = AirtableAdapter(
            base_id=getattr(settings, 'AIRTABLE_BASE_ID', ''),
            table_name="Items"
        )
        
        # Initialize external services
        # These actually connect to JIRA and Airtable APIs
        self.jira_service = JIRAService(
            jira_url=settings.JIRA_API_URL,
            api_key=settings.JIRA_API_KEY,
            timeout=settings.JIRA_TIMEOUT
        )
        self.airtable_service = AirtableService(
            api_key=settings.AIRTABLE_API_KEY,
            base_id=getattr(settings, 'AIRTABLE_BASE_ID', ''),
            timeout=settings.AIRTABLE_TIMEOUT
        )
        
        # Configure each site with name, service, and adapter
        # This makes it easy to add more sources in the future
        self.sites = {
            "jira": {
                "name": "JIRA Inventory",
                "service": self.jira_service,
                "adapter": self.jira_adapter
            },
            "airtable": {
                "name": "Airtable Warehouse",
                "service": self.airtable_service,
                "adapter": self.airtable_adapter
            }
        }
    
    async def federated_search(
        self,
        query: SearchQuery,
        sites: List[str],
        sort_by: str = "relevance",
        limit: int = 50,
        offset: int = 0
    ) -> Tuple[List[InventoryResult], Dict[str, SiteStatus]]:
        """
        Execute federated search across multiple inventory services.
        
        This is the main function that:
        1. Queries all sites in parallel (using asyncio.gather)
        2. Collects results from all sites
        3. Groups results by SKU (device type)
        4. Counts available vs assigned devices
        5. Sorts and paginates results
        6. Returns results with performance stats
        
        Args:
            query: What to search for (contains text, field, filters)
            sites: Which sites to search (empty = all sites)
            sort_by: How to sort results (relevance, available_desc, etc.)
            limit: Maximum results to return (for pagination)
            offset: Skip first N results (for pagination)
        
        Returns:
            Tuple of (results list, site status dictionary)
            - results: List of InventoryResult objects (grouped by SKU)
            - sites_status: Dict with status info for each site
        """
        # Dictionary to track status of each site query
        sites_status = {}
        
        # Determine which sites to query
        # If sites list is empty, search all sites
        sites_to_query = sites if sites else list(self.sites.keys())
        
        # === STEP 1: FAN-OUT (Send queries to all sites in parallel) ===
        # Create a list of async tasks - one for each site
        # These tasks run in parallel, not sequentially
        search_tasks = [
            self._search_site(site_id, query)
            for site_id in sites_to_query
        ]
        
        # === STEP 2: GATHER (Wait for all responses to come back) ===
        # asyncio.gather: Run all tasks at the same time, wait for all to finish
        # return_exceptions=True: If one fails, continue with others
        site_results = await asyncio.gather(*search_tasks, return_exceptions=True)
        
        # === STEP 3: AGGREGATE (Combine results from all sites) ===
        # Dictionary to store results grouped by SKU
        aggregated_results = {}
        
        # Process results from each site
        for site_id, site_result in zip(sites_to_query, site_results):
            # Check if this site's search had an exception (error)
            if isinstance(site_result, Exception):
                logger.error(f"Error querying site {site_id}: {str(site_result)}")
                # Record the error in site status
                sites_status[site_id] = SiteStatus(
                    status="error",
                    response_time_ms=0,
                    error=str(site_result)
                )
            else:
                # Successful search result
                matches, status = site_result
                sites_status[site_id] = status
                
                # Add each match to the aggregated results, grouped by SKU
                for match in matches:
                    sku = match.sku
                    # If this is the first time seeing this SKU, create entry
                    if sku not in aggregated_results:
                        aggregated_results[sku] = {
                            "sku": sku,
                            "name": match.name,
                            "description": match.description,
                            "matches": []  # Will hold all devices with this SKU
                        }
                    
                    # Add this device to the list
                    aggregated_results[sku]["matches"].append(match)
        
        # === STEP 4: BUILD RESULTS with aggregation statistics ===
        # For each SKU (device type), calculate counts
        results = []
        for sku, data in aggregated_results.items():
            matches = data["matches"]
            # Count how many devices are available vs assigned
            available_count = sum(1 for m in matches if m.status == "available")
            assigned_count = sum(1 for m in matches if m.status == "assigned")
            
            # Create InventoryResult object with aggregated stats
            result = InventoryResult(
                sku=data["sku"],
                name=data["name"],
                description=data["description"],
                matches=matches,
                total_devices=len(matches),
                available_count=available_count,
                assigned_count=assigned_count
            )
            results.append(result)
        
        # === STEP 5: SORT RESULTS ===
        results = self._sort_results(results, sort_by)
        
        # === STEP 6: PAGINATE (Apply limit and offset) ===
        # Like a bookmark system: skip first N (offset), take next M (limit)
        paginated_results = results[offset:offset + limit]
        
        return paginated_results, sites_status
    
    async def _search_site(self, site_id: str, query: SearchQuery) -> Tuple[List[InventoryMatch], SiteStatus]:
        """
        Search a single inventory site.
        
        This function:
        1. Validates the site ID
        2. Records start time for performance measurement
        3. Either loads mock data (for testing) or calls the real service
        4. Handles errors gracefully
        5. Returns results and status
        
        Args:
            site_id: Which site to search (jira or airtable)
            query: The search query
        
        Returns:
            Tuple of (matches list, site status)
            - matches: List of InventoryMatch objects found
            - status: SiteStatus with response time and any errors
        
        Raises:
            ValueError: If site_id is unknown
        """
        # Validate the site exists
        if site_id not in self.sites:
            raise ValueError(f"Unknown site: {site_id}")
        
        # Record start time to measure how long this takes
        start_time = time.time()
        adapter = self.sites[site_id]["adapter"]
        
        try:
            # === MOCK MODE: Return fake data for testing ===
            # Useful for development without real API access
            if settings.MOCK_MODE:
                # Simulate network delay (JIRA is faster than Airtable in this simulation)
                await asyncio.sleep(0.1 + (0.05 if site_id == "airtable" else 0))
                
                # Load mock data from JSON files
                matches = get_mock_results(query.text, query.field, [site_id])
                
                response_time = int((time.time() - start_time) * 1000)
                logger.debug(f"Mock search for {site_id}: found {len(matches)} items")
                
                return matches, SiteStatus(
                    status="success",
                    response_time_ms=response_time,
                    items_found=len(matches)
                )
            
            # === REAL MODE: Query actual external service ===
            service = self.sites[site_id]["service"]
            
            # Step 1: Convert our query format to external service format
            # Example: Convert "find by name" to how JIRA expects it
            external_query = adapter.search_query_to_external_format(query)
            logger.debug(f"Converted query for {site_id}: {external_query}")
            
            # Step 2: Execute the search on the external service
            # This makes the actual API call (await for response)
            response = await service.search_inventory(external_query)
            
            # Step 3: Convert external response back to our format
            # Example: Convert JIRA response to InventoryMatch objects
            matches = adapter.external_response_to_inventory_matches(response)
            
            # Calculate how long the search took
            response_time = int((time.time() - start_time) * 1000)
            
            return matches, SiteStatus(
                status="success",
                response_time_ms=response_time,
                items_found=len(matches)
            )
            
        except asyncio.TimeoutError:
            # Site took too long to respond
            response_time = int((time.time() - start_time) * 1000)
            logger.warning(f"Timeout querying site {site_id}")
            return [], SiteStatus(
                status="timeout",
                response_time_ms=response_time,
                error="Request timeout"
            )
        except Exception as e:
            # Any other error occurred
            response_time = int((time.time() - start_time) * 1000)
            logger.error(f"Error querying site {site_id}: {str(e)}")
            return [], SiteStatus(
                status="error",
                response_time_ms=response_time,
                error=str(e)
            )
    
    def _sort_results(self, results: List[InventoryResult], sort_by: str) -> List[InventoryResult]:
        """
        Sort search results based on specified sort order.
        
        This function allows users to sort results different ways:
        - available_desc: Most available devices first
        - available_asc: Least available devices first
        - site: Results from different sites grouped together
        - relevance (default): Keep original order (assumed relevant)
        
        Args:
            results: List of InventoryResult objects
            sort_by: Sort order preference
        
        Returns:
            Sorted list of results
        
        Example:
            # Sort by most available first
            sorted_results = self._sort_results(results, "available_desc")
        """
        if sort_by == "available_desc":
            # Most available first (devices with more availability show first)
            return sorted(results, key=lambda x: x.available_count, reverse=True)
        elif sort_by == "available_asc":
            # Least available first (focus on scarce devices)
            return sorted(results, key=lambda x: x.available_count)
        elif sort_by == "site":
            # Group by site (show results from more sites first)
            return sorted(results, key=lambda x: len(x.matches), reverse=True)
        else:  # relevance (default)
            # Keep original order (assumed to be relevant)
            return results
