"""Query schemas."""

from pydantic import BaseModel
from typing import List, Dict, Any, Optional


class Source(BaseModel):
    """Source citation."""
    chunk_index: int
    document_id: int
    content: str
    similarity: float


class QueryRequest(BaseModel):
    """RAG query request."""
    query: str
    top_k: Optional[int] = None
    similarity_threshold: Optional[float] = None
    filter_metadata: Optional[Dict[str, Any]] = None


class QueryResponse(BaseModel):
    """RAG query response."""
    query: str
    response: str
    sources: List[Source]
    metadata: Dict[str, Any]

