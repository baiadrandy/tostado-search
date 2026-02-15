# API Reference

## Base URL

```
http://localhost:8000/api/v1
```

## Authentication

Bearer token (optional in mock mode, required in production):

```bash
Authorization: Bearer <token>
```

## Endpoints

### Search

**POST** `/search`

Execute federated search across inventory systems.

**Request Body**:

```json
{
  "query": {
    "text": "PUMP",
    "filters": {
      "quantity_min": null,
      "quantity_max": null,
      "location": null
    }
  },
  "sites": ["jira", "airtable"],
  "sort_by": "relevance",
  "limit": 50,
  "offset": 0
}
```

**Response**:

```json
{
  "results": [
    {
      "sku": "PUMP-2024-V2",
      "description": "Hydraulic Pump Model 2024 V2",
      "matches": [
        {
          "site_id": "jira",
          "quantity": 42,
          "location": "Warehouse A",
          "assignee": "Jane Doe",
          "external_id": "PROJ-456",
          "last_updated": "2024-02-15T10:30:00Z"
        }
      ],
      "total_quantity": 70,
      "available_sites": 2
    }
  ],
  "execution_time_ms": 145,
  "search_id": "fd2fe369-9a3d-4026-9949-3f61892cf73f",
  "sites_status": {
    "jira": {
      "status": "success",
      "response_time_ms": 75,
      "items_found": 1
    },
    "airtable": {
      "status": "success",
      "response_time_ms": 70,
      "items_found": 1
    }
  }
}
```

**Query Parameters**:

- `query.text` (string, required): Search text
- `query.field` (string, default "name"): Field to search in - "sku", "name", or "description"
- `query.filters` (object, optional): Filter criteria
  - `quantity_min` (integer, optional): Minimum quantity
  - `quantity_max` (integer, optional): Maximum quantity
  - `location` (string, optional): Warehouse location
- `sites` (array, optional): Sites to search ("jira", "airtable"). Empty = all sites
- `sort_by` (string, default "relevance"): Sort order - "relevance", "quantity_asc", "quantity_desc", "site"
- `limit` (integer, default 50, max 500): Results per page
- `offset` (integer, default 0): Pagination offset

**Example Searches**:

```bash
# Search by device name
curl -X POST http://localhost:8000/api/v1/search \
  -H "Content-Type: application/json" \
  -d '{
    "query": {"text": "Pixel", "field": "name", "filters": null},
    "sites": [],
    "sort_by": "relevance",
    "limit": 50,
    "offset": 0
  }'

# Search by SKU
curl -X POST http://localhost:8000/api/v1/search \
  -H "Content-Type: application/json" \
  -d '{
    "query": {"text": "IPHONE", "field": "sku", "filters": null},
    "sites": ["jira", "airtable"],
    "sort_by": "relevance",
    "limit": 20,
    "offset": 0
  }'

# Search by description with filters
curl -X POST http://localhost:8000/api/v1/search \
  -H "Content-Type: application/json" \
  -d '{
    "query": {
      "text": "testing",
      "field": "description",
      "filters": {
        "quantity_min": 1,
        "location": null
      }
    },
    "sites": [],
    "sort_by": "relevance",
    "limit": 10,
    "offset": 0
  }'
```

---

### Health Check

**GET** `/health`

Check backend health status.

**Response**:

```json
{
  "status": "healthy",
  "timestamp": "2024-02-15T10:30:00Z",
  "version": "1.0.0"
}
```

**Example**:

```bash
curl http://localhost:8000/api/v1/health
```

---

## Interactive API Documentation

The backend provides interactive API documentation:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

These provide:

- Interactive endpoint testing
- Request/response examples
- Automatic schema documentation
- Try-it-out functionality

---

## Error Responses

All errors follow this format:

```json
{
  "detail": "Error message describing what went wrong"
}
```

**Common HTTP Status Codes**:

- `200 OK`: Request successful
- `400 Bad Request`: Invalid request parameters
- `401 Unauthorized`: Missing or invalid authentication token
- `404 Not Found`: Endpoint not found
- `500 Internal Server Error`: Backend error
- `503 Service Unavailable`: Backend unavailable

**Example Error Response**:

```json
{
  "detail": "Search text cannot be empty"
}
```

---

## Rate Limiting

No rate limiting configured in development mode. Production deployments may implement rate limiting via nginx/gateway.

---

## Testing Queries with Mock Data

When `MOCK_MODE=true`, the backend uses mock data. Try these searches:

| Query     | Field       | Expected Results                     |
| --------- | ----------- | ------------------------------------ |
| `Pixel`   | name        | Google Pixel 7a, Google Pixelbook Go |
| `IPHONE`  | sku         | iPhone 14 Pro, iPhone 15 Pro Max     |
| `testing` | description | 6+ devices with "testing" in desc    |
| `MacBook` | name        | MacBook Air 13-inch M2, MacBook Pro  |
| `Samsung` | name        | Galaxy S24 Ultra, Galaxy Z Fold 5    |

---

## Configuration

Backend configuration via environment variables (`.env`):

```bash
# Server
DEBUG=false
HOST=0.0.0.0
PORT=8000
MOCK_MODE=true

# Logging
LOG_LEVEL=INFO

# External APIs (for production)
JIRA_API_URL=https://jira.example.com
JIRA_API_KEY=your-key
AIRTABLE_API_KEY=your-key
AIRTABLE_BASE_ID=base-id
```
