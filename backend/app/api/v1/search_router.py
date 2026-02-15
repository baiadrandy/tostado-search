"""
Search endpoints
"""
from fastapi import APIRouter, Depends, HTTPException
import logging
import uuid
import time

from app.models.search import SearchRequest, SearchResponse, InventoryResult, SiteStatus
from app.services.search_service import SearchService

router = APIRouter(prefix="/search", tags=["search"])
logger = logging.getLogger(__name__)


@router.post("/", response_model=SearchResponse)
async def execute_search(request: SearchRequest):
    """
    Execute a federated search across inventory services
    
    - **query**: Search parameters (text and optional filters)
    - **sites**: List of site IDs to search (empty = all sites)
    - **sort_by**: Sort order for results
    - **limit**: Maximum results to return
    - **offset**: Pagination offset
    """
    search_id = str(uuid.uuid4())
    start_time = time.time()
    
    logger.info(f"Search started: {search_id}", extra={"search_id": search_id})
    
    try:
        service = SearchService()
        
        # Execute federated search
        results, sites_status = await service.federated_search(
            query=request.query,
            sites=request.sites or [],
            sort_by=request.sort_by,
            limit=request.limit,
            offset=request.offset
        )
        
        execution_time = int((time.time() - start_time) * 1000)
        
        response = SearchResponse(
            search_id=search_id,
            query=request.query,
            results=results,
            total_results=len(results),
            execution_time_ms=execution_time,
            sites_status=sites_status
        )
        
        logger.info(
            f"Search completed: {search_id}",
            extra={
                "search_id": search_id,
                "results_count": len(results),
                "execution_time_ms": execution_time
            }
        )
        
        return response
        
    except Exception as e:
        logger.error(f"Search failed: {search_id} - {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
