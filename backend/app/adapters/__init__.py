"""
Adapters for converting between Flynn's Device Management Search payload and external service APIs
"""
from .base_adapter import BaseAdapter
from .jira_adapter import JiraAdapter
from .airtable_adapter import AirtableAdapter

__all__ = ['BaseAdapter', 'JiraAdapter', 'AirtableAdapter']
