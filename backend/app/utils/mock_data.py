"""Mock data for development and testing - loads from JSON files"""

import json
import logging
import os
from typing import List, Dict, Any
from pathlib import Path
from app.models.search import InventoryMatch

logger = logging.getLogger(__name__)

# Get the data directory path
DATA_DIR = Path(__file__).parent.parent.parent / "data"
JIRA_DATA_FILE = DATA_DIR / "mock_jira_data.json"
AIRTABLE_DATA_FILE = DATA_DIR / "mock_airtable_data.json"


def _load_mock_data_from_file(file_path: Path) -> List[Dict[str, Any]]:
    """Load mock data from a JSON file"""
    try:
        if not file_path.exists():
            logger.warning(f"Mock data file not found: {file_path}")
            return []
        
        with open(file_path, 'r') as f:
            data = json.load(f)
            return data.get('items', [])
    except Exception as e:
        logger.error(f"Error loading mock data from {file_path}: {str(e)}")
        return []


def _get_all_mock_inventory_data() -> List[Dict[str, Any]]:
    """Load all mock data from both JIRA and Airtable files"""
    jira_items = _load_mock_data_from_file(JIRA_DATA_FILE)
    airtable_items = _load_mock_data_from_file(AIRTABLE_DATA_FILE)
    return jira_items + airtable_items


def get_mock_results(query_text: str, query_field: str = "name", sites: List[str] = None) -> List[InventoryMatch]:
    """
    Get mock search results filtered by query text and field
    
    Args:
        query_text: Search query text
        query_field: Field to search in: 'sku', 'name', or 'description'
        sites: List of sites to filter by (["jira", "airtable"])
    
    Returns:
        List of InventoryMatch objects
    """
    if not sites:
        sites = ["jira", "airtable"]
    
    # Validate field
    valid_fields = ["sku", "name", "description"]
    if query_field not in valid_fields:
        query_field = "name"  # Default to name
    
    query_lower = query_text.lower()
    results = []
    
    # Load fresh data each time (allows live editing of JSON files)
    mock_data = _get_all_mock_inventory_data()
    
    for item in mock_data:
        # Check if site matches
        if item.get("site") not in sites:
            continue
        
        # Check if query matches the specified field (case-insensitive)
        field_value = item.get(query_field, "")
        if query_lower in field_value.lower():
            match = InventoryMatch(
                sku=item["sku"],
                name=item.get("name"),
                description=item["description"],
                site_id=item["site"],
                device_id=item.get("device_id"),
                location=item["location"],
                assigned_to=item.get("assigned_to"),
                status=item.get("status"),
                external_id=item["source_id"],
            )
            results.append(match)
    
    logger.debug(f"Mock search for '{query_text}' in field '{query_field}' for {sites}: found {len(results)} items")
    return results


def get_all_mock_skus() -> List[str]:
    """Get all unique SKUs from mock data files"""
    mock_data = _get_all_mock_inventory_data()
    return list(set(item["sku"] for item in mock_data))


def get_mock_by_sku(sku: str) -> List[InventoryMatch]:
    """Get all records for a specific SKU from mock data files"""
    results = []
    mock_data = _get_all_mock_inventory_data()
    
    for item in mock_data:
        if item["sku"].lower() == sku.lower():
            match = InventoryMatch(
                sku=item["sku"],
                name=item.get("name"),
                description=item["description"],
                site_id=item["site"],
                device_id=item.get("device_id"),
                location=item["location"],
                assigned_to=item.get("assigned_to"),
                status=item.get("status"),
                external_id=item["source_id"],
            )
            results.append(match)
    return results
