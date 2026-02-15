"""
Base adapter interface for converting between Flynn's Device Management Search and external service APIs
"""
from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional
from app.models.search import SearchQuery, InventoryMatch


class BaseAdapter(ABC):
    """Abstract base adapter for external service integrations"""

    @abstractmethod
    def search_query_to_external_format(self, query: SearchQuery) -> Dict[str, Any]:
        """
        Convert Flynn query to external service API format
        
        Args:
            query: SearchQuery object containing text and filters
            
        Returns:
            Dict formatted for the external service API
        """
        pass

    @abstractmethod
    def external_response_to_inventory_matches(self, response: Any) -> List[InventoryMatch]:
        """
        Convert external service API response to Flynn InventoryMatch format
        
        Args:
            response: Response from external service API
            
        Returns:
            List of InventoryMatch objects
        """
        pass

    @abstractmethod
    def get_service_name(self) -> str:
        """Get the service name (e.g., 'jira', 'airtable')"""
        pass

    @abstractmethod
    def build_external_url(self, item_id: str) -> str:
        """Build a direct link to the item in the external service"""
        pass
