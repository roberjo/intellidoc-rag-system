"""Document schemas."""

from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Dict, Any, List


class DocumentUpload(BaseModel):
    """Document upload response."""
    id: int
    filename: str
    file_type: str
    file_size: int
    status: str
    message: str


class DocumentResponse(BaseModel):
    """Document information response."""
    id: int
    filename: str
    file_type: str
    file_size: int
    status: str
    error_message: Optional[str] = None
    metadata: Dict[str, Any] = {}
    upload_date: datetime
    processed_at: Optional[datetime] = None
    chunk_count: int = 0
    
    class Config:
        from_attributes = True


class DocumentList(BaseModel):
    """List of documents response."""
    documents: List[DocumentResponse]
    total: int

