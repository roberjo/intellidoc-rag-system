"""Query routes for RAG."""

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from datetime import datetime
import json
import time

from app.models.database import get_db
from app.models.user import User
from app.models.query_log import QueryLog
from app.schemas.query import QueryRequest, QueryResponse, Source
from app.auth.dependencies import get_current_active_user
from app.services.rag import get_rag_service

router = APIRouter()


@router.post("", response_model=QueryResponse)
async def query(
    query_request: QueryRequest,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Execute a RAG query.
    
    Args:
        query_request: Query request with text and parameters
        current_user: Current authenticated user
        db: Database session
        
    Returns:
        Query response with answer and sources
    """
    start_time = time.time()
    
    try:
        # Execute RAG query
        rag_service = get_rag_service()
        result = rag_service.query(
            user_id=current_user.id,
            query_text=query_request.query,
            top_k=query_request.top_k,
            similarity_threshold=query_request.similarity_threshold,
            filter_metadata=query_request.filter_metadata
        )
        
        # Calculate response time
        response_time = int((time.time() - start_time) * 1000)
        
        # Log query
        query_log = QueryLog(
            user_id=current_user.id,
            query=query_request.query,
            response=result["response"],
            sources=[s for s in result["sources"]],
            response_time=response_time
        )
        db.add(query_log)
        db.commit()
        
        # Format response
        sources = [
            Source(
                chunk_index=s["chunk_index"],
                document_id=s["document_id"],
                content=s["content"],
                similarity=s["similarity"]
            )
            for s in result["sources"]
        ]
        
        return QueryResponse(
            query=result["query"],
            response=result["response"],
            sources=sources,
            metadata=result["metadata"]
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Query failed: {str(e)}"
        )


@router.post("/stream")
async def query_stream(
    query_request: QueryRequest,
    current_user: User = Depends(get_current_active_user)
):
    """
    Execute a streaming RAG query.
    
    Args:
        query_request: Query request with text and parameters
        current_user: Current authenticated user
        
    Returns:
        Streaming response
    """
    async def generate():
        """Generate streaming response."""
        try:
            rag_service = get_rag_service()
            
            for chunk in rag_service.stream_query(
                user_id=current_user.id,
                query_text=query_request.query,
                top_k=query_request.top_k,
                similarity_threshold=query_request.similarity_threshold
            ):
                # Format as Server-Sent Events
                data = json.dumps(chunk)
                yield f"data: {data}\n\n"
            
            # Send completion event
            yield "data: [DONE]\n\n"
            
        except Exception as e:
            error_data = json.dumps({"error": str(e)})
            yield f"data: {error_data}\n\n"
    
    return StreamingResponse(
        generate(),
        media_type="text/event-stream"
    )

