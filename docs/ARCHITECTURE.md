# Federated Inventory Search Service - Architecture Document

**Project:** Flynn's Device Management Search Tool - Federated Device Inventory Discovery  
**Date:** February 14, 2026  
**Status:** Design Phase

---

## Table of Contents

1. [Executive Summary](#executive-summary)
2. [System Architecture](#system-architecture)
3. [Component Overview](#component-overview)
4. [Data Flow](#data-flow)
5. [Technology Stack](#technology-stack)
6. [Deployment Architecture](#deployment-architecture)
7. [Security Architecture](#security-architecture)
8. [Performance & Scalability](#performance--scalability)
9. [Error Handling & Resilience](#error-handling--resilience)
10. [API Specifications](#api-specifications)

---

## Executive Summary

The Federated Inventory Search Service is a web application designed to provide a unified search interface across distributed inventory management systems. The system enables users to search for inventory items across up to 10 different sites in parallel, with results aggregated and presented in real-time.

**Key Characteristics:**

- **Architecture Type:** Federated search with aggregation pattern
- **Frontend:** ReactJS single-page application (stateless)
- **Backend:** Single-instance Python REST API (FastAPI)
- **Authentication:** Upstream gateway handles OneID OIDC
- **Data Sources:** JIRA and Airtable APIs
- **Concurrent Users:** 100 (single instance capable)
- **Performance Target:** < 5 seconds for federated searches
- **Deployment Model:** On-premise (single server)

---

## System Architecture

### High-Level System Diagram

```
┌──────────────────────────────────────────────────────────────────────┐
│                     CORPORATE NETWORK                               │
├──────────────────────────────────────────────────────────────────────┤
│                                                                   │
│  ┌───────────────────────────────────────────────────────────────┐ │
│  │         AUTHENTICATION GATEWAY (Upstream)                     │ │
│  │              OneID OIDC Integration                           │ │
│  │         Issues JWT, Identifies Users                          │ │
│  └───────────────────────────┬────────────────────────────────────┘ │
│                              │ Bearer Token (JWT)                   │
│  ┌──────────────────────────┴──────────────────────────────────────┐ │
│  │         FRONTEND SERVICE (React)                              │ │
│  │  • Single Instance or CDN                                    │ │
│  │  • No Authentication Logic                                   │ │
│  │  • Passes Bearer Token to Backend                            │ │
│  └──────────────────────────┬───────────────────────────────────────┘ │
│                             │ HTTP/REST + JWT                        │
│  ┌──────────────────────────▼──────────────────────────────────────┐ │
│  │       BACKEND SERVICE (FastAPI - Single Instance)             │ │
│  │                                                               │ │
│  │  ┌───────────────────────────────────────────────────────┐   │ │
│  │  │  • Search API                                         │   │ │
│  │  │  • Federation Engine                                  │   │ │
│  │  │  • Result Aggregation                                 │   │ │
│  │  │  • Request Logging                                    │   │ │
│  │  │  • Optional JWT Validation (discovery)                │   │ │
│  │  └───────────────────────────────────────────────────────┘   │ │
│  └──────────────────────┬──────────────────────────────────────────┘ │
│                         │                                            │
│                    ┌────┼─────────┬──────────────┬──────────────┐    │
│                    ▼    ▼         ▼              ▼              ▼    │
│                ┌──────┐  ┌──────────────┐  ┌──────────┐  ┌──────┐  │
│                │Site 1│  │  Site 2     │  │ Site N   │  │OneID │  │
│                │(JIRA)│  │(Airtable)   │  │(...)     │  │(Opt) │  │
│                │ API  │  │  API        │  │  API     │  │OAuth2│  │
│                └──────┘  └──────────────┘  └──────────┘  └──────┘  │
│                                                                    │
└──────────────────────────────────────────────────────────────────────┘
```

---

## Component Overview

### 1. **Frontend Application (ReactJS)**

**Responsibilities:**

- Search query composition and submission
- Site selection and filtering
- Results visualization (table/list views)
- Pagination and sorting controls
- Error state handling and display
- Pass Bearer token to backend (received from gateway)

**Key Features:**

- Progressive result loading
- Real-time error indicators per site
- Search history (browser-based)
- Responsive design
- No authentication logic (handled upstream)

**Dependencies:**

- React Router (navigation)
- Axios/Fetch (HTTP client)
- State management (Redux/Context API)
- UI Framework (Material-UI/Ant Design)

---

### 2. **Python Backend API (FastAPI)**

**Responsibilities:**

- Federated search orchestration
- Parallel request coordination to inventory services
- Result aggregation and deduplication
- Optional in-memory caching
- Error handling and retry logic
- Request/response logging
- Optional JWT validation (discovery phase)

**Note on Authentication:**
Authentication is handled upstream by the gateway. The backend receives the user context via JWT Bearer token. Token validation and OneID OAuth2 interaction may occur in the backend during discovery phase, but is not required for MVP.

**Core Services (No Authentication Service Required):**

#### 2.2 Search Service

```
POST /api/v1/search              → Execute federated search
GET  /api/v1/search/{search_id}  → Get search results
GET  /api/v1/search/history      → Retrieve search history
```

#### 2.3 Site Management Service

```
GET  /api/v1/sites               → List all configured sites
GET  /api/v1/sites/{site_id}     → Get site details
GET  /api/v1/sites/{site_id}/status → Health check
```

**Architecture Pattern:**

```python
# Pseudocode flow
class SearchAggregator:
    async def federated_search(query, sites):
        1. Validate query parameters
        2. Fan-out: Create parallel requests to each site
        3. Gather: Collect responses with timeout
        4. Aggregate: Combine and deduplicate results
        5. Sort: Order by specified criteria
        6. Format results
        7. Return to client
```

---

### 3. **Authentication (Upstream Gateway)**

**Architecture:**

Authentication is handled by an upstream gateway that integrates with OneID. The flow is:

```
User                   Gateway                 OneID          Frontend
  │                      │                       │                │
├──────────────────────────────────────────────────────────────┤
│ 1. Authentication    │                       │                │
│                      ├─────────────────────────────────────────►│
│                      │ OIDC flow              │                │
│                      │◄──────────────────────────────────────┤│
│                      │ Verified + JWT issued                │
│                      │                                       │
├──────────────────────┼───────────────────────────┬──────────┤
│ 2. Authenticated request with JWT Bearer token  │
│    Authorization: Bearer {jwt_token}            │
│                                                  │
│                      │ 3. JWT forwarded downstream            │
│                      │                                        │
```

**Backend Considerations:**

- Backend receives JWT as Bearer token in Authorization header
- Optional: Backend may validate JWT signature using public keys from OneID (discovery phase)
- Optional: Backend may extract user info from JWT claims
- Frontend is unaware of authentication mechanism (handled by gateway)

**Token Strategy (Discovery Phase):**

- **JWT Token:** Issued by OneID, passed through gateway
- **Token Validation:** TBD - backend may or may not validate
- **User Context:** User information may come from JWT claims or request headers
- **Token Lifetime:** Determined by gateway policy

---

## Data Flow

### Search Query Flow (Detailed Sequence)

```
User                Frontend            Backend             Sites
 │                    │                   │                  │
 │ 1. Enter query     │                   │                  │
 ├───────────────────►│                   │                  │
 │                    │ 2. POST /search   │                  │
 │                    │ + Bearer JWT      ├─────────────────►│
 │                    ├──────────────────►│ (Optional: validate)
 │                    │                   │                  │
 │                    │                   │ 3. Extract user  │
 │                    │                   │    context       │
 │                    │                   │                  │
 │                    │                   │ 4. Fan-out       │
 │                    │                   ├─────────────────►│
 │                    │                   ├─────────────────►│
 │                    │                   ├─────────────────►│
 │                    │                   │   (Parallel)     │
 │                    │                   │                  │
 │                    │                   │◄─────────────────┤
 │                    │                   │ Site 1: 150ms    │
 │                    │                   │ Site 2: 320ms    │
 │                    │                   │ Site 3: timeout  │
 │                    │                   │                  │
 │                    │ 5. Aggregate      │                  │
 │                    │    Deduplicate    │                  │
 │                    │    Sort           │                  │
 │                    │                   │                  │
 │                    │ 6. Return results │                  │
 │                    │◄──────────────────┤                  │
 │ Display results    │                   │                  │
 │◄──────────────────►│                   │                  │
 │                    │                   │                  │
```

### Result Aggregation Flow

```
Results from Sites:

Site 1 (JIRA):
├── Item: SKU-001, Qty: 5, Location: Building A
├── Item: SKU-002, Qty: 0, Location: Warehouse 1
└── Item: SKU-003, Qty: 10, Location: Building B

Site 2 (Airtable):
├── Item: SKU-001, Qty: 3, Location: Building C
├── Item: SKU-004, Qty: 2, Location: Distribution Center
└── (SKU-002 not found)

Site 3 (Timeout/Error):
└── Status: Unavailable (error indicator shown)

              ⇓ AGGREGATION LOGIC ⇓

Aggregated Results:
├── SKU-001:
│   ├── Site 1: Qty 5, Building A
│   ├── Site 2: Qty 3, Building C
│   └── Total: Qty 8 available across 2 sites
├── SKU-002:
│   ├── Site 1: Qty 0, Warehouse 1
│   └── Total: Qty 0 (out of stock)
├── SKU-003:
│   ├── Site 1: Qty 10, Building B
│   └── Total: Qty 10 available at 1 site
└── SKU-004:
    ├── Site 2: Qty 2, Distribution Center
    └── Total: Qty 2 available at 1 site

⚠️  Site 3 unavailable - partial results shown
```

---

## Technology Stack

### Frontend

| Component     | Technology                   | Rationale                             |
| ------------- | ---------------------------- | ------------------------------------- |
| Framework     | React 18+                    | Component-based UI, large ecosystem   |
| Build Tool    | Vite                         | Fast development, modern bundling     |
| HTTP Client   | Axios                        | Promise-based, interceptor support    |
| State Mgmt    | Redux Toolkit                | Complex state for search/results      |
| UI Library    | Material-UI v5               | Rich components, accessibility        |
| Routing       | React Router v6              | SPA navigation, lazy loading          |
| Forms         | React Hook Form              | Lightweight, performant validation    |
| Testing       | Jest + React Testing Library | Comprehensive coverage                |
| Auth Handling | Built-in (Bearer token)      | No auth logic needed, gateway handles |

### Backend

| Component    | Technology         | Rationale                                    |
| ------------ | ------------------ | -------------------------------------------- |
| Framework    | FastAPI            | Async, auto-docs (OpenAPI), high performance |
| Language     | Python 3.11+       | Rapid development, rich ecosystem            |
| Async        | Asyncio + aiohttp  | Non-blocking I/O for parallel requests       |
| HTTP Client  | aiohttp or httpx   | Async HTTP client for external APIs          |
| Validation   | Pydantic           | Type hints, data validation                  |
| Optional JWT | PyJWT              | If JWT validation needed (discovery)         |
| Logging      | Python logging     | Standard logging to stdout/files             |
| Testing      | pytest             | Industry standard, fixtures                  |
| Deployment   | Uvicorn + Gunicorn | ASGI server, worker processes                |

### Infrastructure

| Component        | Technology                          |
| ---------------- | ----------------------------------- |
| Containerization | Docker (optional) or direct process |
| Web Server       | Uvicorn + Gunicorn                  |
| Reverse Proxy    | Nginx                               |
| SSL/TLS          | Handled by upstream gateway         |

---

## Deployment Architecture

### On-Premise Single Instance Deployment

```
┌──────────────────────────────────────────────────────────────────────┐
│                      CORPORATE NETWORK                              │
├──────────────────────────────────────────────────────────────────────┤
│                                                                    │
│  ┌───────────────────────────────────────────────────────────────┐ │
│  │         AUTHENTICATION GATEWAY (Upstream)                     │ │
│  │              OneID OIDC Integration                           │ │
│  │         Issues JWT, Identifies Users                          │ │
│  └───────────────────────────┬────────────────────────────────────┘ │
│                              │ Bearer Token (JWT)                   │
│  ┌──────────────────────────┴──────────────────────────────────────┐ │
│  │         FRONTEND SERVICE (React)                              │ │
│  │  • Single Instance or CDN                                    │ │
│  │  • No Authentication Logic                                   │ │
│  │  • Passes Bearer Token to Backend                            │ │
│  └──────────────────────────┬───────────────────────────────────────┘ │
│                             │ HTTP/REST + JWT                        │
│  ┌──────────────────────────▼──────────────────────────────────────┐ │
│  │       BACKEND SERVICE (FastAPI - Single Instance)             │ │
│  │                                                               │ │
│  │  ┌───────────────────────────────────────────────────────┐   │ │
│  │  │  • Search API                                         │   │ │
│  │  │  • Federation Engine                                  │   │ │
│  │  │  • Result Aggregation                                 │   │ │
│  │  │  • Request Logging                                    │   │ │
│  │  │  • Optional JWT Validation (discovery)                │   │ │
│  │  │                                                        │   │ │
│  │  │  Uvicorn (ASGI) + Gunicorn (worker processes)         │   │ │
│  │  │  Workers: 2-4 (based on CPU cores)                    │   │ │
│  │  └───────────────────────────────────────────────────────┘   │ │
│  └──────────────────────┬──────────────────────────────────────────┘ │
│                         │                                            │
│                    ┌────┼─────────┬──────────────┬──────────────┐    │
│                    ▼    ▼         ▼              ▼              ▼    │
│                ┌──────┐  ┌──────────────┐  ┌──────────┐  ┌──────┐  │
│                │Site 1│  │  Site 2     │  │ Site N   │  │OneID │  │
│                │(JIRA)│  │(Airtable)   │  │(...)     │  │(Opt) │  │
│                │ API  │  │  API        │  │  API     │  │OAuth2│  │
│                └──────┘  └──────────────┘  └──────────┘  └──────┘  │
│                                                                    │
└──────────────────────────────────────────────────────────────────────┘
```

**Single Instance Deployment Details:**

- **Frontend:** Served by Nginx (static assets), no authentication required
- **Backend:** Single FastAPI instance with Gunicorn workers
- **Memory footprint:** ~200-500MB (Python + FastAPI + connections)
- **CPU:** 2-4 cores recommended for 100 concurrent users
- **Stateless design:** Can be restarted without affecting users
- **Logging:** Stdout to be captured by container/system logging
- **Health checks:** `/health` endpoint for monitoring

### Deployment Configuration (Optional Docker)

**File Structure (if using Docker):**

```
deployment/
├── Dockerfile.backend
├── Dockerfile.frontend
├── nginx/
│   └── nginx.conf
├── requirements.txt
└── .env.production
```

**Or direct installation:**

```
setup/
├── install-backend.sh
├── install-frontend.sh
├── requirements.txt
└── systemd/
    └── flynn-search-backend.service
```

---

## Security Architecture

### Authentication (Upstream Gateway)

**Backend Authentication Strategy:**

- **JWT Validation:** Optional - may validate JWT signature using OneID public keys
- **User Extraction:** May extract user claims from JWT or request headers
- **OAuth2 Interaction:** TBD during discovery phase

**Configuration (If JWT Validation Implemented):**

```
OIDC_PROVIDER_URL: https://oneid.company.com
OIDC_JWKS_URI: https://oneid.company.com/.well-known/jwks.json
EXPECTED_AUDIENCE: flynn-search
EXPECTED_ISSUER: https://oneid.company.com
```

### Data Security

1. **In Transit:**
   - HTTPS/TLS 1.3 for all communications (handled by gateway and nginx)
   - JWT tokens in Authorization header
   - Secure connections to JIRA/Airtable APIs (credentials in env vars)

2. **At Rest:**
   - No persistent data storage
   - No sensitive data retained

3. **Access Control:**
   - Authentication handled upstream (no backend logic)
   - Optional JWT validation in backend
   - Rate limiting via nginx or reverse proxy
   - No database access control needed

### Secret Management

```
Environment Variables (via .env / secrets manager):
├── JIRA_API_KEY
├── JIRA_API_URL
├── AIRTABLE_API_KEY
├── AIRTABLE_BASE_ID
├── (OPTIONAL) OIDC_JWKS_URI
├── (OPTIONAL) JWT_VALIDATION_ENABLED
└── (OPTIONAL) LOG_LEVEL
```

---

## Performance & Scalability

### Performance Targets

| Metric                     | Target    | Strategy                           |
| -------------------------- | --------- | ---------------------------------- |
| Search Response Time (p50) | 2 seconds | Parallel async requests to sites   |
| Search Response Time (p99) | 5 seconds | Timeout handling, partial results  |
| API Availability           | 99%+      | Single instance with health checks |
| Backend Concurrency        | 100 users | Gunicorn workers (4-8) + async     |

### Scalability Considerations

**Current Single Instance:**

- Adequate for 100 concurrent users
- ~200-500MB memory footprint
- CPU-bound by parallel API calls

**Future Horizontal Scaling (if needed):**

- Add load balancer (nginx, HAProxy)
- Multiple backend instances
- Database for audit/history (future)

**Optimization Strategies:**

- Async/await for parallel site queries
- Connection pooling for external APIs
- Request timeout tuning (currently 4 seconds)

**Connection Pooling:**

- HTTP: Keepalive/connection reuse for external APIs
- aiohttp or httpx client pools

---

## Error Handling & Resilience

### Error Scenarios and Responses

```
Scenario 1: One Site Unavailable
├── Action: Continue with other sites
├── User: Sees results from available sites
└── Indicator: "Site X unavailable" message

Scenario 2: Timeout on One Site (> 4 sec)
├── Action: Move to next site, partial aggregation
├── User: Gets results from responding sites
└── Indicator: Timeout marker on Site X

Scenario 3: All Sites Timeout
├── Action: Return empty results with error message
├── User: "All sources unavailable" message
└── Indicator: Empty search results

Scenario 4: Database Connection Error
├── Action: Retry with exponential backoff
├── User: "Please try again" message after 3 retries
└── Code: HTTP 503 Service Unavailable

Scenario 5: Authentication Failure
├── Action: Redirect to OneID login
├── User: Redirected to login page
└── Code: HTTP 401 Unauthorized
```

### Retry Strategy

```python
MAX_RETRIES = 3
BASE_DELAY = 0.5  # seconds
EXPONENTIAL_BASE = 2

Retry delays: 0.5s, 1s, 2s
Total max wait: 3.5 seconds
```

### Circuit Breaker Pattern

```
State Machine for Site Connectivity:

CLOSED (Normal)
    │ Failure threshold exceeded (3 failures)
    ▼
OPEN (Stop requests for 30s)
    │ After 30s timeout
    ▼
HALF_OPEN (Test with single request)
    │ Request succeeds
    ▼
CLOSED (Resume normal operation)
    │ Request fails
    ▼
OPEN (Retry timer restarts)
```

---

## API Specifications

### Health Check Endpoint

```http
# Health check
GET /health
Response (200): { status: "healthy", version: "1.0.0" }

# Optional: JWT validation (discovery phase)
GET /auth/validate
Header: Authorization: Bearer {jwt_token}
Response: { valid: true, user_id: "user-123", exp: 1707900000 }
(Only if backend needs to validate JWT)
```

### Search API

```http
# Execute federated search
POST /api/v1/search
Header: Authorization: Bearer {access_token}
Content-Type: application/json

Request:
{
    "query": {
        "text": "SKU-001",
        "filters": {
            "quantity_min": 1,
            "quantity_max": 1000
        }
    },
    "sites": ["site1", "site2"],  // or [] for all sites
    "sort_by": "quantity_desc",    // quantity_asc, site, relevance
    "limit": 50,
    "offset": 0
}

Response (200 OK):
{
    "search_id": "search-uuid-123",
    "query": { ... },
    "results": [
        {
            "sku": "SKU-001",
            "description": "Widget A",
            "matches": [
                {
                    "site_id": "site1",
                    "quantity": 5,
                    "location": "Building A",
                    "assignee": "John Doe"
                },
                {
                    "site_id": "site2",
                    "quantity": 3,
                    "location": "Warehouse 1"
                }
            ],
            "total_quantity": 8,
            "available_sites": 2
        }
    ],
    "total_results": 1,
    "execution_time_ms": 1240,
    "sites_status": {
        "site1": { "status": "success", "response_time": 150 },
        "site2": { "status": "success", "response_time": 320 },
        "site3": { "status": "timeout", "error": "Request exceeded 4s" }
    }
}
```

### Sites API

```http
# List all sites
GET /api/v1/sites
Header: Authorization: Bearer {access_token}

Response:
{
    "sites": [
        {
            "id": "site1",
            "name": "JIRA Inventory",
            "source_type": "jira",
            "is_active": true,
            "status": "healthy"
        },
        {
            "id": "site2",
            "name": "Airtable Warehouse",
            "source_type": "airtable",
            "is_active": true,
            "status": "healthy"
        }
    ]
}

# Get site health status
GET /api/v1/sites/{site_id}/status

Response:
{
    "site_id": "site1",
    "status": "healthy",
    "last_check": "2026-02-14T10:30:00Z",
    "response_time_ms": 145,
    "error_rate": 0.0
}
```

---

## Implementation Roadmap

### Phase 1: MVP (4 weeks)

- [ ] Basic Frontend (search form + results table)
- [ ] Backend search orchestration
- [ ] JIRA integration
- [ ] OneID authentication
- [ ] Basic error handling

### Phase 2: Enhancement (3 weeks)

- [ ] Airtable integration
- [ ] Result filtering and sorting
- [ ] Search history

### Phase 3: Production (2 weeks)

- [ ] Load testing and optimization
- [ ] Security hardening
- [ ] Deployment automation
- [ ] Monitoring and logging
- [ ] Documentation

---

## Monitoring & Observability

### Key Metrics to Track

```
Application Metrics:
├── Search latency (p50, p95, p99)
├── Error rate by type
├── Site availability per source
└── Concurrent active users

Infrastructure Metrics:
├── CPU/Memory utilization
├── Database connection pool usage
└── Network bandwidth

Business Metrics:
├── Searches per day
├── Average results per search
└── User retention
```

### Logging Strategy

```
Log Levels:
├── ERROR: Search failures, timeout, auth errors
├── WARN: Partial results, slow queries, retries
├── INFO: Search requests, completion status
└── DEBUG: Query details, timing breakdowns

Log Format (JSON):
{
    "timestamp": "2026-02-14T10:30:00Z",
    "level": "INFO",
    "service": "search-api",
    "user_id": "user-123",
    "request_id": "req-456",
    "message": "Search completed",
    "duration_ms": 1240,
    "sites_queried": 3,
    "results_count": 15
}
```

---

## Appendix: Technology Justifications

### Why FastAPI?

- **Async Support:** Native async/await for parallel site queries without threading
- **Performance:** One of the fastest Python frameworks (nearly on par with Node.js)
- **Documentation:** Auto-generates OpenAPI/Swagger documentation
- **Type Safety:** Pydantic for validation without external dependencies
- **Development Speed:** Minimal boilerplate, productive
- **Single Instance:** Easily runs on modest hardware with Gunicorn workers

### Why ReactJS?

- **Component Reusability:** Search form, results table, filters as reusable components
- **State Management:** Handles complex UI state (search state, filters, pagination)
- **Ecosystem:** Rich library support without being bloated
- **Developer Experience:** Hot module reloading, good dev tools
- **Stateless:** No backend session management required

### Why No Database?

- **Stateless Design:** Simplifies deployment and scaling
- **Real-time Data:** Always fetches from authoritative sources (JIRA, Airtable)
- **Discovery Phase:** Authentication model still being validated

### Why Single Instance?

- **Sufficient for Current Scale:** 100 concurrent users on single modern server
- **Simplicity:** No distributed system complexity
- **Cost Effective:** Minimal infrastructure needed
- **Easy Maintenance:** Single process to manage
- **Future Ready:** Can add scaling and load balancing when needed

---

## Conclusion

This architecture provides a lightweight, stateless federated search system that integrates with existing inventory services through a single-instance backend. Key design decisions prioritize:

1. **Simplicity:** No persistent storage, minimal infrastructure
2. **Upstream Authentication:** Security handled by existing gateway
3. **Async Performance:** Parallel site queries for < 5 second response
4. **Single Instance:** Adequate for current scale (100 concurrent users)
5. **Discovery-Ready:** JWT validation left open for future integration

**Next Steps:**

1. Validate authentication flow with gateway team
2. Confirm JIRA and Airtable API credentials and endpoints
3. Create detailed API specifications
4. Set up development environment
5. Begin Phase 1 implementation (4 weeks)
