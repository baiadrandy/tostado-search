"""
JIRA Integration Service
Handles API communication with JIRA for inventory searches
"""

import logging
import httpx
import asyncio
from typing import List, Dict, Any, Optional
from urllib.parse import quote
from app.models.search import InventoryMatch

logger = logging.getLogger(__name__)


class JIRAService:
    """Service for searching JIRA issues for inventory items"""

    def __init__(self, jira_url: str, api_key: str, timeout: int = 30):
        """
        Initialize JIRA service

        Args:
            jira_url: Base URL of JIRA instance (e.g., https://jira.company.com)
            api_key: API key for authentication
            timeout: Request timeout in seconds
        """
        self.jira_url = jira_url.rstrip('/')
        self.api_key = api_key
        self.timeout = timeout
        self.headers = {
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json',
            'Accept': 'application/json',
        }

    async def search_inventory(
        self,
        query: str,
        filters: Optional[Dict[str, Any]] = None,
    ) -> List[InventoryMatch]:
        """
        Search for inventory items in JIRA

        Args:
            query: Search query text (SKU or description)
            filters: Optional filters (e.g., {'status': 'In Stock'})

        Returns:
            List of InventoryMatch objects found in JIRA
        """
        try:
            # Build JQL query
            jql_parts = [
                'project = INV',  # Inventory project
                f'(summary ~ "{query}" OR description ~ "{query}")',
            ]

            # Add additional filters if provided
            if filters:
                if 'status' in filters:
                    jql_parts.append(f'status = "{filters["status"]}"')
                if 'quantity_min' in filters:
                    jql_parts.append(f'customfield_10000 >= {filters["quantity_min"]}')

            jql = ' AND '.join(jql_parts)
            logger.debug(f'JIRA JQL: {jql}')

            async with httpx.AsyncClient(headers=self.headers, timeout=self.timeout) as client:
                response = await client.get(
                    f'{self.jira_url}/rest/api/3/search',
                    params={
                        'jql': jql,
                        'maxResults': 100,
                        'fields': 'summary,description,customfield_10000,customfield_10001,customfield_10002,assignee',
                    },
                )
                response.raise_for_status()
                data = response.json()

            matches = []
            for issue in data.get('issues', []):
                match = self._parse_jira_issue(issue)
                if match:
                    matches.append(match)

            logger.info(f'JIRA search found {len(matches)} items for query: {query}')
            return matches

        except asyncio.TimeoutError:
            logger.error(f'JIRA search timeout for query: {query}')
            return []
        except Exception as err:
            logger.error(f'JIRA search error for query {query}: {err}')
            return []

    def _parse_jira_issue(self, issue: Dict[str, Any]) -> Optional[InventoryMatch]:
        """
        Parse a JIRA issue into an InventoryMatch object

        Args:
            issue: JIRA issue dictionary from API response

        Returns:
            InventoryMatch object or None if parsing fails
        """
        try:
            fields = issue.get('fields', {})
            summary = fields.get('summary', '')
            description = fields.get('description', '')

            # Extract SKU from summary (assuming format like "SKU-12345")
            sku = summary.split('-')[0] if '-' in summary else summary[:20]

            quantity = fields.get('customfield_10000', 0)  # Quantity field
            location = fields.get('customfield_10001', 'Unknown')  # Location field
            assignee_obj = fields.get('assignee', {})
            assignee = assignee_obj.get('displayName', 'Unassigned') if assignee_obj else 'Unassigned'

            return InventoryMatch(
                sku=sku,
                description=description or summary,
                quantity=int(quantity) if quantity else 0,
                location=location,
                assignee=assignee,
                site='jira',
                source_id=issue.get('key', ''),
                source_url=f'{self.jira_url}/browse/{issue.get("key")}',
            )
        except Exception as err:
            logger.warning(f'Failed to parse JIRA issue {issue.get("key")}: {err}')
            return None

    async def get_site_status(self) -> Dict[str, Any]:
        """
        Check JIRA site health and connectivity

        Returns:
            Status dictionary with health information
        """
        try:
            async with httpx.AsyncClient(headers=self.headers, timeout=self.timeout) as client:
                response = await client.get(
                    f'{self.jira_url}/rest/api/3/myself',
                )
                response.raise_for_status()

            return {
                'site': 'jira',
                'status': 'healthy',
                'message': 'JIRA is accessible',
            }
        except Exception as err:
            logger.error(f'JIRA health check failed: {err}')
            return {
                'site': 'jira',
                'status': 'unhealthy',
                'message': f'JIRA is unavailable: {str(err)}',
            }
