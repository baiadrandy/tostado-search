"""
JIRA adapter for converting between Flynn's Device Management Search and JIRA API formats
"""
from typing import Any, Dict, List, Optional
from app.models.search import SearchQuery, InventoryMatch
from .base_adapter import BaseAdapter


class JiraAdapter(BaseAdapter):
    """Adapter for JIRA API integration"""

    def __init__(self, base_url: str = ""):
        """
        Initialize JIRA adapter
        
        Args:
            base_url: JIRA instance base URL (e.g., https://jira.company.com)
        """
        self.base_url = base_url.rstrip('/')

    def search_query_to_external_format(self, query: SearchQuery) -> Dict[str, Any]:
        """
        Convert Flynn query to JIRA JQL format
        
        Args:
            query: SearchQuery object
            
        Returns:
            Dict with JIRA API parameters
        """
        # Build JQL query string
        jql_parts = []
        
        # Add text search (searches in summary, description, and custom fields)
        if query.text:
            jql_parts.append(f'(summary ~ "{query.text}" OR description ~ "{query.text}")')
        
        # Add filters
        if query.filters:
            if query.filters.location:
                jql_parts.append(f'labels = "{query.filters.location}"')
            if query.filters.quantity_min is not None:
                jql_parts.append(f'customfield_10000 >= {query.filters.quantity_min}')
            if query.filters.quantity_max is not None:
                jql_parts.append(f'customfield_10000 <= {query.filters.quantity_max}')
        
        jql = ' AND '.join(jql_parts) if jql_parts else 'type = Task'
        
        return {
            'jql': jql,
            'maxResults': 50,
            'fields': ['key', 'summary', 'description', 'assignee', 'customfield_10000']
        }

    def external_response_to_inventory_matches(self, response: Any) -> List[InventoryMatch]:
        """
        Convert JIRA API response to InventoryMatch format
        
        Args:
            response: JIRA API response dict
            
        Returns:
            List of InventoryMatch objects
        """
        matches = []
        
        if not isinstance(response, dict) or 'issues' not in response:
            return matches
        
        for issue in response.get('issues', []):
            fields = issue.get('fields', {})
            
            # Extract relevant fields
            sku = fields.get('summary', '').split('-')[0] if '-' in fields.get('summary', '') else fields.get('summary', '')
            quantity = fields.get('customfield_10000', 0) or 0
            assignee = fields.get('assignee', {})
            assignee_name = assignee.get('displayName') if assignee else None
            
            match = InventoryMatch(
                site_id='jira',
                quantity=quantity,
                location='JIRA',
                assignee=assignee_name,
                external_id=issue.get('key'),
                last_updated=fields.get('updated')
            )
            matches.append(match)
        
        return matches

    def get_service_name(self) -> str:
        """Get service name"""
        return 'jira'

    def build_external_url(self, item_id: str) -> str:
        """
        Build JIRA issue URL
        
        Args:
            item_id: JIRA issue key (e.g., 'PROJ-123')
            
        Returns:
            Full URL to the issue
        """
        if not self.base_url:
            return f"https://jira.company.com/browse/{item_id}"
        return f"{self.base_url}/browse/{item_id}"
