# Mock Data Files

This directory contains JSON files for mock inventory data used during development and testing.

## Files

- **mock_jira_data.json** - Mock JIRA inventory items
- **mock_airtable_data.json** - Mock Airtable inventory items

## Format

Each JSON file contains an array of inventory items with the following structure:

```json
{
  "items": [
    {
      "sku": "ITEM-CODE-001",
      "description": "Item Description",
      "quantity": 100,
      "site": "jira" or "airtable",
      "location": "Warehouse Location",
      "assignee": "Person Name",
      "source_id": "External ID",
      "source_url": "Link to item in external service"
    }
  ]
}
```

### Field Descriptions

| Field       | Type    | Description                                                       |
| ----------- | ------- | ----------------------------------------------------------------- |
| sku         | string  | Stock Keeping Unit - the item identifier                          |
| description | string  | Human-readable item description                                   |
| quantity    | integer | Available quantity of the item                                    |
| site        | string  | Source site: "jira" or "airtable"                                 |
| location    | string  | Physical location or warehouse                                    |
| assignee    | string  | Person responsible for the item                                   |
| source_id   | string  | ID in the external service (JIRA issue key or Airtable record ID) |
| source_url  | string  | Direct link to the item in the external service                   |

## Adding Test Data

1. Open `mock_jira_data.json` or `mock_airtable_data.json`
2. Add a new item object to the `items` array
3. Save the file
4. The mock data will be automatically reloaded on the next search

### Example Addition

```json
{
  "items": [
    {
      "sku": "NEW-ITEM-2024",
      "description": "Brand New Test Item",
      "quantity": 250,
      "site": "jira",
      "location": "Warehouse A",
      "assignee": "Test User",
      "source_id": "PROJ-999",
      "source_url": "https://jira.company.com/browse/PROJ-999"
    }
  ]
}
```

## Testing Tips

- **Full text search**: Items are searchable by SKU, description, location, and assignee
- **Case insensitive**: Searches are case-insensitive for easier testing
- **Partial matches**: Partial text matches work (e.g., "PUMP" matches "PUMP-2024-V2")
- **Quantity filters**: Can be tested by modifying the `quantity` field
- **Multiple SKUs**: Same SKU can exist in both JIRA and Airtable with different quantities

## Reloading Mock Data

When running the backend with `MOCK_MODE=true`:

- Changes to these JSON files are automatically picked up on the next search
- No need to restart the backend
- The mock data loader reads from these files each time

## Example Search Results

If you search for "PUMP", you should find:

- PUMP-2024-V2 from JIRA (quantity: 42)
- PUMP-2024-V2 from Airtable (quantity: 28)
- Total across both sites: 70 units

If you search for "2024", you should find:

- PUMP-2024-V2 from both sites
- Other items with "2024" in description
