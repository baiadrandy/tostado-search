# Mock Data Guide

This guide explains how to work with the mock data files for development and testing.

## Overview

Mock data files are stored in `backend/data/` as JSON files. This allows developers and QA to easily modify test data without changing code. Changes are automatically picked up on the next search request.

## Files

- **mock_jira_data.json** - Mock JIRA inventory items
- **mock_airtable_data.json** - Mock Airtable inventory items

## Data Format

Each JSON file contains an array of test devices with this structure:

```json
{
  "items": [
    {
      "sku": "IPHONE-15-PRO-001",
      "name": "iPhone 15 Pro Max",
      "description": "iOS smartphone for app testing",
      "quantity": 3,
      "site": "jira" or "airtable",
      "location": "QA Lab 1 - Shelf A",
      "assignee": "Person Name",
      "source_id": "External ID",
      "source_url": "Link to item in external service"
    }
  ]
}
```

### Field Reference

| Field       | Type    | Description                                        |
| ----------- | ------- | -------------------------------------------------- |
| sku         | string  | Unique device identifier (e.g., IPHONE-15-PRO-001) |
| name        | string  | Device name (e.g., "iPhone 15 Pro Max")            |
| description | string  | Device purpose/testing notes                       |
| quantity    | integer | Available quantity of the item                     |
| site        | string  | Source site: "jira" or "airtable"                  |
| location    | string  | Physical warehouse or storage location             |
| assignee    | string  | Person responsible for the item                    |
| source_id   | string  | ID in external service (JIRA issue key, etc.)      |
| source_url  | string  | Direct link to the item in the external service    |

## Adding or Modifying Test Data

### Quick Steps

1. Open `backend/data/mock_jira_data.json` or `backend/data/mock_airtable_data.json`
2. Add a new item to the `items` array or modify an existing one
3. Save the file
4. The mock data will be automatically reloaded on your next search

### Example

To add a new device entry:

```json
{
  "sku": "IPHONE-14-MINI-001",
  "name": "iPhone 14 mini",
  "description": "Compact iOS device for small screen testing",
  "quantity": 1,
  "site": "jira",
  "location": "QA Lab 1 - Shelf A",
  "assignee": "John Smith",
  "source_id": "PROJ-1234",
  "source_url": "https://jira.company.com/browse/PROJ-1234"
}
```

## Hot Reload

When running in development mode:

- The backend auto-reloads when mock data files change
- Search requests immediately use the new data
- No need to restart the backend server

## Testing Tips

### Testing Search Filters

1. **By Item Name**: Add items with descriptive names
   - Example: "Red Ball", "Blue Ball", "Green Ball"
   - Test searching for "Ball" to find all variations

2. **By SKU**: Add items with structured SKU patterns
   - Example: "PROD-001", "PROD-002", "PROD-003"
   - Test exact SKU search

3. **By Assignee**: Add multiple items assigned to same person
   - Example: Multiple items assigned to "Jane Doe"
   - Test filtering by assignee

4. **By Location**: Add items at different warehouse locations
   - Example: Items in different buildings/shelves
   - Test location-based queries

### Performance Testing

Add 20+ items to mock data files to simulate realistic volumes and test:

- Search performance
- Pagination (if implemented)
- UI responsiveness with larger result sets

### Cross-Service Testing

- Add items to both `mock_jira_data.json` and `mock_airtable_data.json`
- Test federated search combining results from both services
- Verify deduplication works correctly

## Resetting Data

To reset mock data to defaults:

1. Replace content with the original sample items
2. Or delete and recreate the JSON files
3. Backend will automatically load on next request

## Common Device Patterns

### Premium/Flagship Devices

```json
{
  "sku": "IPHONE-15-PRO-MAX-001",
  "name": "iPhone 15 Pro Max",
  "description": "Latest iOS flagship for comprehensive testing",
  "quantity": 1,
  "site": "jira",
  "location": "QA Lab 1 - Premium Section",
  "assignee": "Senior QA Lead",
  "source_id": "PROJ-1001",
  "source_url": "https://jira.company.com/browse/PROJ-1001"
}
```

### Budget/Mid-Range Devices

```json
{
  "sku": "PIXEL-7A-001",
  "name": "Google Pixel 7a",
  "description": "Budget Android device for compatibility testing",
  "quantity": 3,
  "site": "airtable",
  "location": "Mobile Lab - Section B",
  "assignee": "QA Tester",
  "source_id": "recXYZ789ghi012",
  "source_url": "https://airtable.com/..."
}
```

### Tablet Devices for Responsive Testing

```json
{
  "sku": "IPAD-AIR-11-001",
  "name": "iPad Air 11-inch",
  "description": "Tablet for responsive design and web testing",
  "quantity": 2,
  "site": "jira",
  "location": "QA Lab 2 - Cabinet 1",
  "assignee": "Web QA Team",
  "source_id": "PROJ-2001",
  "source_url": "https://jira.company.com/browse/PROJ-2001"
}
```

### Foldable Devices for Special Cases

```json
{
  "sku": "FOLD-5-001",
  "name": "Samsung Galaxy Z Fold 5",
  "description": "Foldable device for unique form factor testing",
  "quantity": 1,
  "site": "airtable",
  "location": "Mobile Lab - Premium Section",
  "assignee": "Specialized QA",
  "source_id": "recABC456def789",
  "source_url": "https://airtable.com/..."
}
```

### Laptop Devices for Development

```json
{
  "sku": "MACBOOK-PRO-16-001",
  "name": "MacBook Pro 16-inch M3 Max",
  "description": "macOS development and iOS testing",
  "quantity": 2,
  "site": "jira",
  "location": "Dev Desk Zone 2",
  "assignee": "Developer",
  "source_id": "PROJ-3001",
  "source_url": "https://jira.company.com/browse/PROJ-3001"
}
```

```json
{
  "sku": "CRITICAL-LOW",
  "description": "Item Running Low",
  "quantity": 2,
  "site": "airtable",
  "location": "Storage Room A",
  "assignee": "Sarah Johnson",
  "source_id": "recXYZ789",
  "source_url": "https://airtable.com/..."
}
```

## Troubleshooting

**Issue**: Mock data not updating after file changes

- **Solution**: Ensure backend is running with auto-reload enabled. Check server logs for errors parsing JSON.

**Issue**: Search returning no results

- **Solution**: Verify search terms match item descriptions or SKUs. Check that item data is properly formatted JSON.

**Issue**: Same item appears multiple times in results

- **Solution**: Check both mock data files - same SKU might exist in both JIRA and Airtable intentionally for testing federated search.
