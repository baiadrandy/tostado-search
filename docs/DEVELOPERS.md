# Flynn's Device Management Search Tool - Developer's Guide

A comprehensive guide for developers taking ownership of Flynn's Device Management Search Tool.

## Table of Contents

1. [Project Overview](#project-overview)
2. [Architecture](#architecture)
3. [Technology Stack](#technology-stack)
4. [Directory Structure](#directory-structure)
5. [Backend Architecture](#backend-architecture)
6. [Frontend Architecture](#frontend-architecture)
7. [State Management](#state-management)
8. [Data Flow](#data-flow)
9. [Development Workflow](#development-workflow)
10. [Testing](#testing)
11. [Deployment](#deployment)
12. [Common Tasks](#common-tasks)
13. [Troubleshooting](#troubleshooting)

---

## Project Overview

**Flynn's Device Management Search Tool** is a federated device inventory search platform that aggregates device data from multiple sources (JIRA, Airtable, etc.) and provides a unified search interface for testers and developers.

### Core Purpose

- **Search**: Users can search for inventory items across multiple systems simultaneously
- **Aggregate**: Results from different sources are combined and unified
- **Filter**: Search by SKU, item name, partial matches, or assignee
- **Optimize**: Caching and parallel requests optimize performance

### Key Features

- 🔍 **Federated Search**: Query multiple inventory systems in parallel
- 🚀 **Fast Results**: Parallel searching and caching reduce latency
- 🔄 **Mock Data**: Complete testing without external API credentials
- 📊 **Aggregation**: Combines results from multiple sources
- 🛠️ **Adapters**: Extensible architecture for adding new data sources
- 🎨 **Modern UI**: React + Material-UI with Redux state management

---

## Architecture

### High-Level Design

```
┌─────────────────────────────────────────────────────────────┐
│                    Frontend (React/Vite)                    │
│  - SearchPage: Multi-field search UI                        │
│  - Redux: State management                                  │
│  - Material-UI: Component library                           │
└─────────────────┬───────────────────────────────────────────┘
                  │ HTTP/REST API
┌─────────────────▼───────────────────────────────────────────┐
│                   Backend (FastAPI)                         │
│  ┌───────────────────────────────────────────────────────┐  │
│  │ Search Service (Orchestration)                        │  │
│  │  - Parallel requests to multiple sites                │  │
│  │  - Result aggregation                                 │  │
│  │  - Caching                                            │  │
│  └────────┬──────────────────────────┬──────────────────┘  │
│           │                          │                     │
│    ┌──────▼──────┐           ┌───────▼────────┐           │
│    │ JIRA Adapter│           │Airtable Adapter│           │
│    └──────┬──────┘           └───────┬────────┘           │
│           │                          │                     │
│    ┌──────▼──────┐           ┌───────▼────────┐           │
│    │JIRA Service │           │Airtable Service│           │
│    └──────┬──────┘           └───────┬────────┘           │
│           │                          │                     │
└───────────┼──────────────────────────┼────────────────────┘
            │                          │
    ┌───────▼───────┐         ┌────────▼──────────┐
    │  JIRA API     │         │  Airtable API     │
    │  (External)   │         │   (External)      │
    └───────────────┘         └───────────────────┘
```

### Key Architectural Concepts

**Adapters Pattern**: Each external service has an adapter that:

- Converts Flynn's Device Management Search queries to the service's API format
- Converts service responses back to InventoryMatch format
- Provides methods to build external URLs

**Federated Search**: Multiple services are queried in parallel, then results are aggregated

**Mock Mode**: When `MOCK_MODE=true`, uses JSON data files instead of real APIs

---

## Technology Stack

### Frontend

- **React 18**: UI framework
- **TypeScript**: Type safety
- **Vite 5**: Build tool with HMR
- **Redux Toolkit**: State management
- **Material-UI v5**: Component library
- **Axios**: HTTP client

### Backend

- **Python 3.11+**: Programming language
- **FastAPI 0.109**: Web framework
- **Uvicorn 0.27**: ASGI server
- **Pydantic v2**: Data validation
- **AsyncIO**: Async operations

### Development

- **VS Code**: Editor configuration included
- **Docker**: Containerization
- **pytest**: Testing framework

---

## Directory Structure

```
flynn-device-search/
├── frontend/                          # React/Vite application
│   ├── src/
│   │   ├── components/               # Reusable React components
│   │   ├── pages/                    # Page components
│   │   │   └── SearchPage.tsx        # Main search UI
│   │   ├── services/
│   │   │   └── api.ts               # Axios client configuration
│   │   ├── state/
│   │   │   ├── store.ts             # Redux store setup
│   │   │   └── slices/
│   │   │       └── searchSlice.ts   # Search state & reducers
│   │   ├── App.tsx                  # Main app component
│   │   ├── main.tsx                 # Entry point
│   │   └── index.css                # Global styles
│   ├── public/                       # Static files
│   ├── package.json                 # Dependencies
│   ├── vite.config.ts              # Vite configuration
│   └── tsconfig.json               # TypeScript config
│
├── backend/                          # FastAPI application
│   ├── app/
│   │   ├── main.py                 # FastAPI app initialization
│   │   ├── core/
│   │   │   ├── config.py           # Configuration & settings
│   │   │   └── logging.py          # Logging setup
│   │   ├── api/
│   │   │   └── v1/                 # API v1 routes
│   │   │       ├── search.py       # Search endpoints
│   │   │       └── health.py       # Health check endpoints
│   │   ├── models/
│   │   │   └── search.py           # Pydantic models
│   │   ├── services/
│   │   │   └── search_service.py   # Core search logic
│   │   ├── adapters/               # External service adapters
│   │   │   ├── base_adapter.py     # Abstract adapter
│   │   │   ├── jira_adapter.py     # JIRA-specific adapter
│   │   │   └── airtable_adapter.py # Airtable-specific adapter
│   │   ├── integrations/
│   │   │   ├── jira_service.py     # JIRA API client
│   │   │   └── airtable_service.py # Airtable API client
│   │   └── utils/
│   │       └── mock_data.py        # Mock data loader
│   ├── data/
│   │   ├── mock_jira_data.json     # JIRA test data
│   │   ├── mock_airtable_data.json # Airtable test data
│   │   └── README.md               # Data format documentation
│   ├── requirements.txt            # Python dependencies
│   ├── .env.example                # Environment variables example
│   └── pytest.ini                  # Pytest configuration
│
├── docs/
│   ├── README.md                   # Project overview
│   ├── ARCHITECTURE.md             # Architecture decisions
│   ├── TESTING_SETUP.md           # Testing guide
│   ├── DEBUG_REFERENCE.md         # Debug quick reference
│   └── QUICKSTART.md              # 5-minute quick start
│
├── .vscode/
│   ├── launch.json                # Debug configurations
│   ├── tasks.json                 # Build/run tasks
│   └── settings.json              # Editor settings
│
├── .gitignore
├── DEVELOPMENT_SETUP.md           # Development environment setup
├── SETUP_COMPLETE.txt             # Setup summary
└── README.md                      # Main project README
```

---

## Backend Architecture

### Core Modules

#### 1. **Models** (`app/models/search.py`)

Defines the data structures using Pydantic v2:

```python
class SearchQuery(BaseModel):
    text: str                      # Search text
    filters: Optional[SearchFilters]

class SearchFilters(BaseModel):
    quantity_min: Optional[int]
    quantity_max: Optional[int]
    location: Optional[str]

class InventoryMatch(BaseModel):
    site_id: str
    quantity: int
    location: str
    assignee: Optional[str]
    external_id: Optional[str]
```

#### 2. **Search Service** (`app/services/search_service.py`)

Core orchestration logic:

```python
class SearchService:
    async def federated_search(
        query: SearchQuery,
        sites: List[str],
        sort_by: str,
        limit: int,
        offset: int
    ) -> Tuple[List[InventoryResult], Dict[str, SiteStatus]]:
        # 1. Parallel search across sites (using adapters)
        # 2. Aggregate results
        # 3. Sort and paginate
        # 4. Return results with metadata
```

**Key Features**:

- Parallel async requests using `asyncio.gather()`
- Result aggregation by SKU
- Error handling per-site

#### 3. **Adapters** (`app/adapters/`)

Convert between Flynn format and external service formats:

```python
class BaseAdapter(ABC):
    def search_query_to_external_format(query) -> Dict
    def external_response_to_inventory_matches(response) -> List[InventoryMatch]
    def build_external_url(item_id) -> str
    def get_service_name() -> str
```

**Why Adapters?**

- Isolates service-specific logic
- Makes adding new services easy
- Enables testing each service independently
- Keeps main search service clean

#### 4. **Mock Data** (`app/utils/mock_data.py`)

Loads from JSON files for testing:

```python
def get_mock_results(query_text: str, sites: List[str]) -> List[InventoryMatch]
```

**Features**:

- Loads from `backend/data/*.json` files
- Reloads on each request (live editing)
- Searchable by SKU, description, location, assignee
- Perfect for testing without credentials

### API Endpoints

**Base Path**: `/api/v1`

| Endpoint  | Method | Purpose                  |
| --------- | ------ | ------------------------ |
| `/search` | POST   | Execute federated search |
| `/health` | GET    | Health check             |

### Configuration

Set via environment variables or `.env` file:

```bash
# Server
DEBUG=true
HOST=0.0.0.0
PORT=8000

# Mock Mode
MOCK_MODE=true              # Use mock data instead of real APIs

# Logging
LOG_LEVEL=DEBUG

# External APIs (optional)
JIRA_API_URL=https://...
JIRA_API_KEY=...
AIRTABLE_API_KEY=...
AIRTABLE_BASE_ID=...
```

---

## Frontend Architecture

### Core Modules

#### 1. **Search Page** (`src/pages/SearchPage.tsx`)

Main UI component with four search fields:

```tsx
- Item Name (exact match)
- Partial Name (fuzzy match)
- SKU Number (product code)
- Assignee (person name)
- Sites selector (JIRA, Airtable)
```

**Key Functions**:

- Collects user input from multiple fields
- Combines fields into single search query
- Dispatches Redux actions
- Renders results

#### 2. **Redux State** (`src/state/slices/searchSlice.ts`)

Manages search state:

```typescript
interface SearchState {
  itemName: string;
  itemNamePartial: string;
  sku: string;
  assignee: string;
  selectedSites: string[];
  results: any[];
  isLoading: boolean;
  error: string | null;
  executionTime: number;
}
```

**Actions**:

- `setItemName`, `setItemNamePartial`, `setSku`, `setAssignee`
- `setSelectedSites`, `setResults`, `setLoading`, `setError`
- `setSearchMetadata`, `clearSearch`

#### 3. **API Client** (`src/services/api.ts`)

Axios configuration for backend communication:

```typescript
class SearchAPI {
  async search(request) -> response
  async healthCheck() -> status
}
```

**Features**:

- Base URL: `http://127.0.0.1:8000`
- Automatic Bearer token injection (if available)
- Error handling with logging
- CORS-enabled for cross-origin requests

### Component Tree

```
App
├── AppBar (Header with title)
└── Container
    └── Router
        └── Routes
            └── Route "/"
                └── SearchPage
                    ├── Search Form (4 fields)
                    ├── Sites Selector
                    ├── Search/Clear Buttons
                    ├── Error Alert (conditional)
                    └── Results Display (conditional)
```

### User Interaction Flow

1. **User enters search criteria**
   - Redux state updates via `setItemName`, etc.

2. **User clicks Search or presses Enter**
   - `buildSearchQuery()` combines fields
   - Redux state updates: `setLoading(true)`
   - API call: `searchAPI.search(query)`

3. **API returns results**
   - Redux state updates: `setLoading(false)`, `setResults()`
   - Component re-renders with results

4. **Results display**
   - Shows count, execution time
   - Lists items in cards with SKU, description, quantity

---

## State Management

### Redux Architecture

**Store Setup** (`src/state/store.ts`):

```typescript
const store = configureStore({
  reducer: {
    search: searchReducer,
  },
});
```

**Why Redux?**

- Single source of truth for search state
- Easy debugging with Redux DevTools
- Predictable state updates
- Scalable for adding new features

### State Flow

```
User Input (SearchPage)
    ↓
Redux Action (e.g., setItemName)
    ↓
Reducer Updates State
    ↓
Component Re-renders with New State
    ↓
API Call (if needed)
    ↓
API Response
    ↓
Redux Action (setResults)
    ↓
Reducer Updates State
    ↓
Component Re-renders with Results
```

### Using Redux in Components

```typescript
const dispatch = useDispatch();
const search = useSelector((state: RootState) => state.search);

// Update state
dispatch(setItemName(value));

// Read state
console.log(search.itemName);
```

---

## Data Flow

### Complete Search Flow

```
1. FRONTEND (User Action)
   ├─ User enters "PUMP" in SKU field
   ├─ Clicks Search button
   └─ Redux: setLoading(true)

2. API CALL
   ├─ Axios POST to http://127.0.0.1:8000/api/v1/search
   └─ Payload:
      {
        "query": {
          "text": "PUMP",
          "filters": null
        },
        "sites": ["jira", "airtable"],
        "sort_by": "relevance",
        "limit": 50,
        "offset": 0
      }

3. BACKEND (Search Service)
   ├─ Parallel requests:
   │  ├─ JIRA:
   │  │  ├─ Convert query via JiraAdapter
   │  │  ├─ Execute search (or load mock data)
   │  │  └─ Convert response via JiraAdapter
   │  └─ Airtable:
   │     ├─ Convert query via AirtableAdapter
   │     ├─ Execute search (or load mock data)
   │     └─ Convert response via AirtableAdapter
   ├─ Aggregate results
   │  └─ Combine PUMP-2024-V2 from both sites
   ├─ Sort results
   ├─ Paginate (apply limit/offset)

4. RESPONSE
   ├─ Status: 200 OK
   ├─ Body:
      {
        "results": [
          {
            "sku": "PUMP-2024-V2",
            "description": "Hydraulic Pump...",
            "matches": [...],
            "total_quantity": 70,
            "available_sites": 2
          }
        ],
        "execution_time_ms": 145
      }

5. FRONTEND (Display Results)
   ├─ Redux: setLoading(false)
   ├─ Redux: setResults(response.results)
   ├─ Redux: setSearchMetadata({...})
   └─ Component re-renders with results
```

---

## Development Workflow

### Starting Development

**Option 1: VS Code Debug Mode** (Recommended)

```
1. Press Ctrl+Shift+D
2. Select "Full Stack (Backend + Frontend)"
3. Click green play button
4. Both services start with debugging enabled
5. Access: http://localhost:3000 (frontend)
```

**Option 2: Manual Terminals**

```
Terminal 1 (Backend):
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1  # Windows
pip install -r requirements.txt
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

Terminal 2 (Frontend):
cd frontend
npm install
npm run dev
```

### Hot Reload

**Backend** (Python):

- Edit files in `backend/app/`
- Uvicorn auto-restarts on save
- Browser refresh shows changes

**Frontend** (React):

- Edit files in `frontend/src/`
- Vite HMR updates instantly
- No browser refresh needed

### Making Changes

**To add a search field**:

1. Add field to `SearchState` in `searchSlice.ts`
2. Add action creator (e.g., `setNewField`)
3. Add reducer logic
4. Add input field to SearchPage.tsx
5. Update `buildSearchQuery()` to include new field

**To add a new data source**:

1. Create `backend/app/adapters/new_service_adapter.py` extending `BaseAdapter`
2. Create `backend/app/integrations/new_service.py` with API client
3. Add to sites dict in `SearchService.__init__()`
4. Add option to frontend site selector

**To modify mock data**:

1. Edit `backend/data/mock_jira_data.json` or `mock_airtable_data.json`
2. Save file
3. Run search in frontend - new data loaded automatically

---

## Testing

### Backend Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app

# Run specific test
pytest tests/test_search_service.py::test_federated_search

# Verbose output
pytest -v
```

### Frontend Testing

```bash
# Run tests (if configured)
npm test

# Watch mode
npm test -- --watch

# Coverage
npm test -- --coverage
```

### Manual Testing

**Test Queries** (with mock data enabled):

- "PUMP" → Find PUMP-2024-V2 (both sites)
- "SENSOR" → Find SENSOR-TEMP-001 (JIRA only)
- "2024" → Find items with 2024 in description
- "John" → Find items assigned to John Smith

**Expected Results**:

- All searches return aggregated results
- Total quantity = sum across sites
- Available sites shows how many sources had the item

---

## Deployment

### Docker Deployment

**Build Images**:

```bash
docker build -f backend/Dockerfile -t flynn-search-backend:latest ./backend
docker build -f frontend/Dockerfile -t flynn-search-frontend:latest ./frontend
```

**Docker Compose**:

```bash
docker-compose up -d
```

**Configuration**:

- Set environment variables in `.env` file
- Backend will run on `8000`
- Frontend will run on `3000`

### Production Checklist

- [ ] Set `DEBUG=false` in backend
- [ ] Set real JIRA/Airtable credentials
- [ ] Set `MOCK_MODE=false` in backend
- [ ] Configure CORS origins properly
- [ ] Set up proper logging
- [ ] Enable JWT validation if needed
- [ ] Set up monitoring/alerting
- [ ] Load test the system
- [ ] Set up CI/CD pipeline

---

## Common Tasks

### Add a Search Filter

**Example: Add location filter to search**

1. **Update Backend Model** (`app/models/search.py`):

   ```python
   class SearchFilters(BaseModel):
       location: Optional[str] = None
   ```

2. **Update Adapter** (`app/adapters/jira_adapter.py`):

   ```python
   if query.filters.location:
       jql_parts.append(f'location = "{query.filters.location}"')
   ```

3. **Update Frontend** (`src/state/slices/searchSlice.ts`):

   ```typescript
   export interface SearchState {
     location: string;
   }
   setLocation: (state, action) => {
     state.location = action.payload;
   };
   ```

4. **Update SearchPage** (`src/pages/SearchPage.tsx`):
   ```tsx
   <TextField
     label="Location"
     value={search.location}
     onChange={(e) => dispatch(setLocation(e.target.value))}
   />
   ```

### Add a New Data Source

**Example: Add ServiceNow**

1. **Create Adapter** (`app/adapters/servicenow_adapter.py`):

   ```python
   class ServiceNowAdapter(BaseAdapter):
       def search_query_to_external_format(self, query) -> Dict:
           # Convert to ServiceNow API format
           pass
       def external_response_to_inventory_matches(self, response) -> List:
           # Convert ServiceNow response
           pass
   ```

2. **Create Service** (`app/integrations/servicenow_service.py`):

   ```python
   class ServiceNowService:
       async def search_inventory(self, query) -> Dict:
           # Call ServiceNow API
           pass
   ```

3. **Register in SearchService** (`app/services/search_service.py`):

   ```python
   self.servicenow_adapter = ServiceNowAdapter()
   self.sites["servicenow"] = {
       "name": "ServiceNow",
       "service": servicenow_service,
       "adapter": self.servicenow_adapter
   }
   ```

4. **Add to Frontend** (`src/pages/SearchPage.tsx`):
   ```tsx
   <MenuItem value="servicenow">ServiceNow</MenuItem>
   ```

### Debug a Search Issue

1. **Check Backend Logs**:

   ```
   Look in terminal where backend is running
   Set LOG_LEVEL=DEBUG for verbose output
   ```

2. **Check Frontend DevTools**:

   ```
   Press F12 in browser
   Network tab: Check API request/response
   Console: Check for JavaScript errors
   Redux DevTools: Check state changes
   ```

3. **Enable Mock Mode**:

   ```
   Set MOCK_MODE=true to isolate backend issues
   Set MOCK_MODE=false to test real API integration
   ```

4. **Set Breakpoints**:
   ```
   Backend: Use VS Code debugger (Ctrl+Shift+D)
   Frontend: Use browser DevTools
   ```

---

## Troubleshooting

### Frontend Won't Start

**Error**: `Cannot find module 'vite'`

**Solution**:

```bash
cd frontend
npm install
npm run dev
```

### Backend Returns 404

**Error**: `GET /api/v1/search 404 Not Found`

**Solution**:

- Check backend is running on port 8000
- Check frontend VITE_API_URL is `http://127.0.0.1:8000`
- Check API endpoint path is `/api/v1/search`

### No Search Results

**Check**:

1. Is MOCK_MODE=true? Check `backend/.env`
2. Check mock data files exist: `backend/data/*.json`
3. Check search query is not empty
4. Check selected sites match data files
5. Look for errors in backend logs

### CORS Issues

**Error**: `Access to XMLHttpRequest blocked by CORS policy`

**Solution**:

- Backend already has CORS enabled
- Check frontend URL matches CORS origins
- Check `fetch` not being blocked by browser extensions

### State Not Updating

**Check**:

1. Redux DevTools: Are actions being dispatched?
2. Check reducers are properly handling actions
3. Check component is connected via `useSelector`
4. Check no typos in action names

### Performance Issues

**Check**:

1. Too many results? Check pagination
2. Network latency? Check execution times in results
3. Browser DevTools: Check for large JSON payloads

---

## Architecture Decision Records (ADRs)

### ADR-001: Use Adapters for Service Integration

**Status**: Accepted

**Decision**: Use adapter pattern for converting between Flynn format and external service formats

**Rationale**:

- Isolates service-specific logic
- Makes code testable and maintainable
- Enables easy addition of new services
- Follows SOLID principles

### ADR-002: Mock Data via JSON Files

**Status**: Accepted

**Decision**: Load mock data from JSON files that QA can edit

**Rationale**:

- Developers and QA can test without credentials
- No code changes needed to add test data
- Live reload allows iterative testing
- Familiar format for non-engineers

### ADR-003: Redux for Frontend State

**Status**: Accepted

**Decision**: Use Redux Toolkit for frontend state management

**Rationale**:

- Single source of truth for search state
- Predictable state updates
- Easy debugging
- Scales well as UI grows

---

## Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [React Documentation](https://react.dev/)
- [Redux Toolkit Documentation](https://redux-toolkit.js.org/)
- [Material-UI Documentation](https://mui.com/)
- [Vite Documentation](https://vitejs.dev/)
- [Pydantic Documentation](https://docs.pydantic.dev/latest/)

---

## Getting Help

1. **Check existing documentation**:
   - `DEVELOPMENT_SETUP.md` - Setup guide
   - `DEBUG_REFERENCE.md` - Quick debugging tips
   - `TESTING_SETUP.md` - Testing guide

2. **Check backend logs**:
   - Terminal where backend is running
   - Set `LOG_LEVEL=DEBUG`

3. **Check frontend logs**:
   - Browser DevTools (F12)
   - Network tab for API calls
   - Console for JavaScript errors

4. **Check git history**:
   ```bash
   git log --oneline
   git show <commit>
   ```

---

**Last Updated**: February 15, 2026

**Current Version**: 1.0.0

**Maintainers**: Development Team
