"""Document management routes."""

from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from sqlalchemy.orm import Session
from datetime import datetime
from typing import List
import os

from app.models.database import get_db
from app.models.user import User
from app.models.document import Document
from app.models.chunk import Chunk
from app.schemas.document import DocumentUpload, DocumentResponse, DocumentList
from app.auth.dependencies import get_current_active_user
from app.services.parsers import ParserFactory
from app.services.chunking import TextChunker
from app.services.embeddings import get_embedding_service
from app.services.vector_store import get_vector_store
from app.config import settings

router = APIRouter()


@router.post("/upload", response_model=DocumentUpload, status_code=status.HTTP_201_CREATED)
async def upload_document(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Upload and process a document.
    
    Args:
        file: Uploaded file
        current_user: Current authenticated user
        db: Database session
        
    Returns:
        Document upload response
        
    Raises:
        HTTPException: If file type not supported or processing fails
    """
    # Validate file type
    file_extension = os.path.splitext(file.filename)[1].lower()
    if file_extension not in settings.ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"File type {file_extension} not supported. Allowed: {settings.ALLOWED_EXTENSIONS}"
        )
    
    # Read file content
    file_content = await file.read()
    file_size = len(file_content)
    
    # Validate file size
    if file_size > settings.MAX_FILE_SIZE:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail=f"File too large. Maximum size: {settings.MAX_FILE_SIZE / (1024*1024)}MB"
        )
    
    # Create document record
    document = Document(
        user_id=current_user.id,
        filename=file.filename,
        file_type=file_extension.lstrip('.'),
        file_size=file_size,
        status="processing"
    )
    db.add(document)
    db.commit()
    db.refresh(document)
    
    try:
        # Parse document
        parsed_data = ParserFactory.parse_document(file_content, file.filename)
        text = parsed_data["text"]
        metadata = parsed_data["metadata"]
        
        # Update document metadata
        document.metadata = metadata
        
        # Chunk text
        chunker = TextChunker()
        chunks_data = chunker.chunk_by_paragraphs(text, metadata)
        
        if not chunks_data:
            raise ValueError("No content extracted from document")
        
        # Generate embeddings
        embedding_service = get_embedding_service()
        chunk_texts = [chunk["content"] for chunk in chunks_data]
        embeddings = embedding_service.embed_batch(chunk_texts)
        
        # Store in vector database
        vector_store = get_vector_store()
        vector_ids = vector_store.add_chunks(
            user_id=current_user.id,
            chunks=chunks_data,
            embeddings=embeddings,
            document_id=document.id
        )
        
        # Save chunks to database
        for idx, (chunk_data, vector_id) in enumerate(zip(chunks_data, vector_ids)):
            chunk = Chunk(
                document_id=document.id,
                content=chunk_data["content"],
                chunk_index=idx,
                vector_id=vector_id,
                metadata=chunk_data.get("metadata", {})
            )
            db.add(chunk)
        
        # Update document status
        document.status = "completed"
        document.processed_at = datetime.utcnow()
        db.commit()
        
        return DocumentUpload(
            id=document.id,
            filename=document.filename,
            file_type=document.file_type,
            file_size=document.file_size,
            status=document.status,
            message=f"Document processed successfully. {len(chunks_data)} chunks created."
        )
        
    except Exception as e:
        # Update document status to failed
        document.status = "failed"
        document.error_message = str(e)
        db.commit()
        
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to process document: {str(e)}"
        )


@router.get("", response_model=DocumentList)
async def list_documents(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    List all documents for the current user.
    
    Args:
        current_user: Current authenticated user
        db: Database session
        
    Returns:
        List of documents
    """
    documents = db.query(Document).filter(
        Document.user_id == current_user.id
    ).order_by(Document.upload_date.desc()).all()
    
    # Add chunk count to each document
    document_responses = []
    for doc in documents:
        chunk_count = db.query(Chunk).filter(Chunk.document_id == doc.id).count()
        doc_dict = {
            "id": doc.id,
            "filename": doc.filename,
            "file_type": doc.file_type,
            "file_size": doc.file_size,
            "status": doc.status,
            "error_message": doc.error_message,
            "metadata": doc.metadata,
            "upload_date": doc.upload_date,
            "processed_at": doc.processed_at,
            "chunk_count": chunk_count
        }
        document_responses.append(DocumentResponse(**doc_dict))
    
    return DocumentList(
        documents=document_responses,
        total=len(document_responses)
    )


@router.get("/{document_id}", response_model=DocumentResponse)
async def get_document(
    document_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Get a specific document.
    
    Args:
        document_id: Document ID
        current_user: Current authenticated user
        db: Database session
        
    Returns:
        Document information
        
    Raises:
        HTTPException: If document not found
    """
    document = db.query(Document).filter(
        Document.id == document_id,
        Document.user_id == current_user.id
    ).first()
    
    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found"
        )
    
    chunk_count = db.query(Chunk).filter(Chunk.document_id == document.id).count()
    
    return DocumentResponse(
        id=document.id,
        filename=document.filename,
        file_type=document.file_type,
        file_size=document.file_size,
        status=document.status,
        error_message=document.error_message,
        metadata=document.metadata,
        upload_date=document.upload_date,
        processed_at=document.processed_at,
        chunk_count=chunk_count
    )


@router.delete("/{document_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_document(
    document_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Delete a document and its chunks.
    
    Args:
        document_id: Document ID
        current_user: Current authenticated user
        db: Database session
        
    Raises:
        HTTPException: If document not found
    """
    document = db.query(Document).filter(
        Document.id == document_id,
        Document.user_id == current_user.id
    ).first()
    
    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Document not found"
        )
    
    # Delete from vector store
    try:
        vector_store = get_vector_store()
        vector_store.delete_document(current_user.id, document_id)
    except Exception as e:
        print(f"Warning: Failed to delete from vector store: {e}")
    
    # Delete from database (cascades to chunks)
    db.delete(document)
    db.commit()
    
    return None

