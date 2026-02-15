"""
Request models for Flynn's Device Management Search API

This file defines the data structures (models) used throughout the application.
Think of these as "templates" that describe what data looks like.

Models serve multiple purposes:
1. Documentation: Tell developers what data to expect
2. Validation: Check that data is in the right format
3. Type Checking: Catch bugs early
4. API Documentation: Auto-generates API docs

These models are built with Pydantic, which automatically:
- Validates that data matches the expected type
- Converts data to the right type (e.g., string "123" → int 123)
- Provides helpful error messages when data is wrong
"""
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any


# ============================================================================
# SEARCH QUERY MODELS - What the user is searching for
# ============================================================================

class SearchFilters(BaseModel):
    """
    Optional filtering criteria for searches.
    
    Filters allow users to narrow down results by specific characteristics.
    All fields are optional - users don't have to use all of them.
    
    Attributes:
        status: Device status filter - 'available' (no tester assigned) or 'assigned' (tester assigned)
        location: Physical location filter (e.g., "QA Lab 1")
        site: Source system filter - 'jira' or 'airtable'
    
    Example:
        {
            "status": "available",
            "location": "QA Lab 1",
            "site": "jira"
        }
    """
    status: Optional[str] = None  # 'available' or 'assigned'
    location: Optional[str] = None
    site: Optional[str] = None


class SearchQuery(BaseModel):
    """
    The actual search query parameters.
    
    This is the core of what a user is searching for.
    
    Attributes:
        text: The search term (e.g., "iPhone", "Pixel")
        field: Which field to search in (sku, name, or description)
        filters: Optional additional filters (see SearchFilters)
    
    Example:
        {
            "text": "iPhone",
            "field": "name",
            "filters": {"status": "available"}
        }
    """
    text: str = Field(..., description="Search text to find")
    field: str = Field(
        "name",
        description="Field to search in: 'sku', 'name', or 'description'"
    )
    filters: Optional[SearchFilters] = None


class SearchRequest(BaseModel):
    """
    Complete request to perform a federated search.
    
    This is what the frontend sends to the backend API when searching.
    
    Attributes:
        query: The search query (what to search for)
        sites: Which inventory systems to search (JIRA, Airtable, or both)
        sort_by: How to sort results (relevance, available_desc, etc.)
        limit: Maximum number of results to return (1-500)
        offset: For pagination (skip first N results)
    
    Example:
        {
            "query": {"text": "iPhone", "field": "name"},
            "sites": ["jira", "airtable"],
            "sort_by": "available_desc",
            "limit": 50,
            "offset": 0
        }
    """
    query: SearchQuery
    sites: Optional[List[str]] = Field(
        None, 
        description="List of site IDs to search. Empty or None for all sites."
    )
    sort_by: Optional[str] = Field(
        "relevance",
        description="Sort order: relevance, available_desc, available_asc, site"
    )
    limit: int = Field(50, ge=1, le=500)  # ge=greater or equal, le=less or equal
    offset: int = Field(0, ge=0)


# ============================================================================
# INVENTORY MODELS - Individual devices and results
# ============================================================================

class InventoryMatch(BaseModel):
    """
    A single device from an inventory system.
    
    This represents ONE physical device (e.g., one iPhone).
    Each device has unique characteristics like device_id and assignment status.
    
    Attributes:
        sku: Product identifier (e.g., "IPHONE-15-PRO-001")
        name: Human-readable device name (e.g., "iPhone 15 Pro Max")
        description: What the device is used for
        site_id: Where this device data comes from (jira or airtable)
        device_id: Unique identifier for this specific device unit (e.g., "IPHONE-15-PRO-001-A")
        location: Physical location in warehouse/office
        assigned_to: Name of tester currently using it, or None if available
        status: "assigned" or "available"
        last_updated: When this device info was last updated
        external_id: ID from the source system (JIRA ticket number, Airtable record ID)
    
    Real-world example:
        {
            "sku": "IPHONE-15-PRO-001",
            "name": "iPhone 15 Pro Max",
            "device_id": "IPHONE-15-PRO-001-A",
            "site_id": "jira",
            "location": "QA Lab 1 - Shelf A",
            "assigned_to": "John Smith",
            "status": "assigned",
            "external_id": "PROJ-123-1"
        }
    """
    sku: str
    name: Optional[str] = None
    description: Optional[str] = None
    site_id: str
    device_id: Optional[str] = None  # Unique ID for THIS specific unit
    location: str
    assigned_to: Optional[str] = None  # None means available!
    status: Optional[str] = None  # "available" or "assigned"
    last_updated: Optional[str] = None
    external_id: Optional[str] = None


class InventoryResult(BaseModel):
    """
    Aggregated result for a device type across all inventory sources.
    
    After searching, results are grouped by SKU (device type).
    This model shows:
    - Device type information (sku, name, description)
    - All matching devices from all sources
    - Aggregate statistics (total devices, how many available vs assigned)
    
    Think of it as: "Here's the iPhone 15 Pro Max, and here's the breakdown
    of all units we have: 5 total, 2 available, 3 assigned"
    
    Attributes:
        sku: Product identifier
        name: Device type name
        description: What this device is for
        matches: List of all matching devices (InventoryMatch objects)
        total_devices: Total number of matching devices
        available_count: How many are NOT assigned to anyone
        assigned_count: How many ARE assigned to testers
    
    Example response:
        {
            "sku": "IPHONE-15-PRO-001",
            "name": "iPhone 15 Pro Max",
            "matches": [
                {device 1},
                {device 2},
                ...
            ],
            "total_devices": 5,
            "available_count": 2,
            "assigned_count": 3
        }
    """
    sku: str
    name: Optional[str] = None
    description: Optional[str] = None
    matches: List[InventoryMatch]  # All individual devices for this SKU
    total_devices: int  # len(matches)
    available_count: int  # How many are available
    assigned_count: int  # How many are assigned


# ============================================================================
# STATUS MODELS - Information about search execution
# ============================================================================

class SiteStatus(BaseModel):
    """
    Status information for querying a single inventory site.
    
    After searching a site (JIRA, Airtable), we track:
    - Whether it succeeded or failed
    - How long it took
    - Any error messages
    
    This helps users understand if all sites were searched successfully.
    
    Attributes:
        status: "success", "timeout", or "error"
        response_time_ms: How many milliseconds the query took
        error: Error message if status is not "success"
        items_found: How many items were found from this site
    
    Example:
        {
            "status": "success",
            "response_time_ms": 92,
            "items_found": 7
        }
    """
    status: str  # success, timeout, error
    response_time_ms: int
    error: Optional[str] = None
    items_found: Optional[int] = None


# ============================================================================
# API RESPONSE MODEL - Complete search response
# ============================================================================

class SearchResponse(BaseModel):
    """
    Complete API response from a federated search.
    
    This is what the frontend receives after searching.
    It contains everything needed to display results and debug issues.
    
    Attributes:
        search_id: Unique identifier for this search (useful for logging)
        query: The query that was executed
        results: List of aggregated results (by device type)
        total_results: How many device types matched
        execution_time_ms: Total time to execute the search
        sites_status: Status of each inventory system queried
    
    Complete example:
        {
            "search_id": "search_12345",
            "query": {"text": "iPhone", "field": "name"},
            "results": [
                {
                    "sku": "IPHONE-15-PRO-001",
                    "name": "iPhone 15 Pro Max",
                    "matches": [...],
                    "total_devices": 5,
                    "available_count": 2,
                    "assigned_count": 3
                }
            ],
            "total_results": 1,
            "execution_time_ms": 154,
            "sites_status": {
                "jira": {
                    "status": "success",
                    "response_time_ms": 92
                },
                "airtable": {
                    "status": "success",
                    "response_time_ms": 155
                }
            }
        }
    """
    results: List[InventoryResult]
    total_results: int
    execution_time_ms: int
    sites_status: Dict[str, SiteStatus]
