"""
Airtable adapter for converting between Flynn's Device Management Search and Airtable API formats
"""
from typing import Any, Dict, List, Optional
from app.models.search import SearchQuery, InventoryMatch
from .base_adapter import BaseAdapter


class AirtableAdapter(BaseAdapter):
    """Adapter for Airtable API integration"""

    def __init__(self, base_id: str = "", table_name: str = "Items"):
        """
        Initialize Airtable adapter
        
        Args:
            base_id: Airtable base ID
            table_name: Table name to query
        """
        self.base_id = base_id
        self.table_name = table_name

    def search_query_to_external_format(self, query: SearchQuery) -> Dict[str, Any]:
        """
        Convert Flynn query to Airtable API format (using filterByFormula)
        
        Args:
            query: SearchQuery object
            
        Returns:
            Dict with Airtable API parameters
        """
        # Build Airtable filterByFormula
        formula_parts = []
        
        # Text search (searches in Name and Description fields)
        if query.text:
            formula_parts.append(
                f'OR(FIND(LOWER("{query.text}"), LOWER({{Name}})), FIND(LOWER("{query.text}"), LOWER({{Description}})))'
            )
        
        # Add filters
        if query.filters:
            if query.filters.location:
                formula_parts.append(f'{{Location}} = "{query.filters.location}"')
            if query.filters.quantity_min is not None:
                formula_parts.append(f'{{Quantity}} >= {query.filters.quantity_min}')
            if query.filters.quantity_max is not None:
                formula_parts.append(f'{{Quantity}} <= {query.filters.quantity_max}')
        
        # Combine formulas with AND
        filter_formula = 'AND(' + ', '.join(formula_parts) + ')' if formula_parts else None
        
        params = {
            'table': self.table_name,
            'maxRecords': 50,
            'fields': ['Name', 'Description', 'SKU', 'Quantity', 'Location', 'Assignee']
        }
        
        if filter_formula:
            params['filterByFormula'] = filter_formula
        
        return params

    def external_response_to_inventory_matches(self, response: Any) -> List[InventoryMatch]:
        """
        Convert Airtable API response to InventoryMatch format
        
        Args:
            response: Airtable API response dict
            
        Returns:
            List of InventoryMatch objects
        """
        matches = []
        
        if not isinstance(response, dict) or 'records' not in response:
            return matches
        
        for record in response.get('records', []):
            fields = record.get('fields', {})
            
            match = InventoryMatch(
                site_id='airtable',
                quantity=fields.get('Quantity', 0) or 0,
                location=fields.get('Location', 'Airtable'),
                assignee=fields.get('Assignee'),
                external_id=record.get('id'),
                last_updated=record.get('createdTime')
            )
            matches.append(match)
        
        return matches

    def get_service_name(self) -> str:
        """Get service name"""
        return 'airtable'

    def build_external_url(self, item_id: str) -> str:
        """
        Build Airtable record URL
        
        Args:
            item_id: Airtable record ID
            
        Returns:
            Full URL to the record
        """
        if not self.base_id:
            return f"https://airtable.com/base/appXXXXXXXXXXXXXX/{item_id}"
        return f"https://airtable.com/base/{self.base_id}/{item_id}"
