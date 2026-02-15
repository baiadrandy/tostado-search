"""
Airtable Integration Service
Handles API communication with Airtable for inventory searches
"""

import logging
import httpx
import asyncio
from typing import List, Dict, Any, Optional
from urllib.parse import quote
from app.models.search import InventoryMatch

logger = logging.getLogger(__name__)


class AirtableService:
    """Service for searching Airtable records for inventory items"""

    BASE_URL = 'https://api.airtable.com/v0'

    def __init__(self, api_key: str, base_id: str, table_name: str = 'Inventory', timeout: int = 30):
        """
        Initialize Airtable service

        Args:
            api_key: Airtable API key
            base_id: Airtable base ID
            table_name: Name of the table to search (default: Inventory)
            timeout: Request timeout in seconds
        """
        self.api_key = api_key
        self.base_id = base_id
        self.table_name = table_name
        self.timeout = timeout
        self.headers = {
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json',
        }

    async def search_inventory(
        self,
        query: str,
        filters: Optional[Dict[str, Any]] = None,
    ) -> List[InventoryMatch]:
        """
        Search for inventory items in Airtable

        Args:
            query: Search query text (SKU or description)
            filters: Optional filters (e.g., {'status': 'In Stock'})

        Returns:
            List of InventoryMatch objects found in Airtable
        """
        try:
            # Build filter formula for Airtable
            filter_formula = (
                f'OR(SEARCH("{query}", {{SKU}}), SEARCH("{query}", {{Description}}))'
            )

            if filters and 'status' in filters:
                filter_formula = f'AND({filter_formula}, {{Status}} = "{filters["status"]}")'

            logger.debug(f'Airtable filter formula: {filter_formula}')

            matches = []
            offset = None

            # Handle pagination
            while True:
                try:
                    async with httpx.AsyncClient(headers=self.headers, timeout=self.timeout) as client:
                        params = {
                            'filterByFormula': filter_formula,
                            'maxRecords': 100,
                        }
                        if offset:
                            params['offset'] = offset

                        response = await client.get(
                            f'{self.BASE_URL}/{self.base_id}/{quote(self.table_name)}',
                            params=params,
                        )
                        response.raise_for_status()
                        data = response.json()

                    for record in data.get('records', []):
                        match = self._parse_airtable_record(record)
                        if match:
                            matches.append(match)

                    offset = data.get('offset')
                    if not offset:
                        break

                except httpx.HTTPStatusError as err:
                    if err.response.status_code == 422:
                        # Invalid formula - fallback to manual filtering
                        logger.warning('Airtable filter formula failed, using fallback search')
                        matches = await self._fallback_search(query, filters)
                    raise
                except Exception as err:
                    logger.error(f'Airtable pagination error: {err}')
                    break

            logger.info(f'Airtable search found {len(matches)} items for query: {query}')
            return matches

        except asyncio.TimeoutError:
            logger.error(f'Airtable search timeout for query: {query}')
            return []
        except Exception as err:
            logger.error(f'Airtable search error for query {query}: {err}')
            return []

    async def _fallback_search(
        self,
        query: str,
        filters: Optional[Dict[str, Any]] = None,
    ) -> List[InventoryMatch]:
        """
        Fallback search without complex filters

        Args:
            query: Search query text
            filters: Optional filters

        Returns:
            List of InventoryMatch objects
        """
        try:
            matches = []
            async with httpx.AsyncClient(headers=self.headers, timeout=self.timeout) as client:
                response = await client.get(
                    f'{self.BASE_URL}/{self.base_id}/{quote(self.table_name)}',
                    params={'maxRecords': 100},
                )
                response.raise_for_status()
                data = response.json()

            for record in data.get('records', []):
                fields = record.get('fields', {})
                sku = str(fields.get('SKU', '')).lower()
                description = str(fields.get('Description', '')).lower()
                query_lower = query.lower()

                if query_lower in sku or query_lower in description:
                    match = self._parse_airtable_record(record)
                    if match:
                        matches.append(match)

            return matches
        except Exception as err:
            logger.error(f'Airtable fallback search failed: {err}')
            return []

    def _parse_airtable_record(self, record: Dict[str, Any]) -> Optional[InventoryMatch]:
        """
        Parse an Airtable record into an InventoryMatch object

        Args:
            record: Airtable record dictionary from API response

        Returns:
            InventoryMatch object or None if parsing fails
        """
        try:
            fields = record.get('fields', {})

            sku = fields.get('SKU', 'UNKNOWN')
            description = fields.get('Description', '')
            quantity = fields.get('Quantity', 0)
            location = fields.get('Location', 'Unknown')
            assignee = fields.get('Assignee', 'Unassigned')

            return InventoryMatch(
                sku=str(sku),
                description=str(description),
                quantity=int(quantity) if quantity else 0,
                location=str(location),
                assignee=str(assignee),
                site='airtable',
                source_id=record.get('id', ''),
                source_url=f'https://airtable.com/appWAcKfGYh7vN2Bh/{self.table_name}/{record.get("id")}',
            )
        except Exception as err:
            logger.warning(f'Failed to parse Airtable record {record.get("id")}: {err}')
            return None

    async def get_site_status(self) -> Dict[str, Any]:
        """
        Check Airtable site health and connectivity

        Returns:
            Status dictionary with health information
        """
        try:
            async with httpx.AsyncClient(headers=self.headers, timeout=self.timeout) as client:
                response = await client.get(
                    f'{self.BASE_URL}/meta/bases',
                )
                response.raise_for_status()

            return {
                'site': 'airtable',
                'status': 'healthy',
                'message': 'Airtable is accessible',
            }
        except Exception as err:
            logger.error(f'Airtable health check failed: {err}')
            return {
                'site': 'airtable',
                'status': 'unhealthy',
                'message': f'Airtable is unavailable: {str(err)}',
            }
