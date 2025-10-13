"""Text chunking service for document processing."""

from typing import List, Dict, Any
from app.config import settings


class TextChunker:
    """Service for chunking text into smaller segments."""
    
    def __init__(
        self,
        chunk_size: int = None,
        chunk_overlap: int = None
    ):
        """
        Initialize text chunker.
        
        Args:
            chunk_size: Size of each chunk in tokens (default from settings)
            chunk_overlap: Overlap between chunks (default from settings)
        """
        self.chunk_size = chunk_size or settings.CHUNK_SIZE
        self.chunk_overlap = chunk_overlap or settings.CHUNK_OVERLAP
    
    def chunk_text(self, text: str, metadata: Dict[str, Any] = None) -> List[Dict[str, Any]]:
        """
        Split text into overlapping chunks.
        
        Args:
            text: Text to chunk
            metadata: Optional metadata to attach to each chunk
            
        Returns:
            List of chunk dictionaries with content and metadata
        """
        if not text or not text.strip():
            return []
        
        # Simple word-based chunking (approximation of tokens)
        # In production, you might use tiktoken or similar for accurate token counting
        words = text.split()
        chunks = []
        
        start_idx = 0
        chunk_index = 0
        
        while start_idx < len(words):
            # Get chunk of words
            end_idx = start_idx + self.chunk_size
            chunk_words = words[start_idx:end_idx]
            chunk_text = " ".join(chunk_words)
            
            # Create chunk metadata
            chunk_metadata = {
                "chunk_index": chunk_index,
                "start_word": start_idx,
                "end_word": min(end_idx, len(words)),
                "total_words": len(words)
            }
            
            # Merge with provided metadata
            if metadata:
                chunk_metadata.update(metadata)
            
            chunks.append({
                "content": chunk_text,
                "metadata": chunk_metadata
            })
            
            # Move start index forward with overlap
            start_idx = end_idx - self.chunk_overlap
            chunk_index += 1
            
            # Prevent infinite loop if chunk_size <= chunk_overlap
            if self.chunk_size <= self.chunk_overlap:
                start_idx = end_idx
        
        return chunks
    
    def chunk_by_paragraphs(
        self,
        text: str,
        metadata: Dict[str, Any] = None,
        max_paragraph_length: int = None
    ) -> List[Dict[str, Any]]:
        """
        Chunk text by paragraphs, respecting document structure.
        
        Args:
            text: Text to chunk
            metadata: Optional metadata to attach to each chunk
            max_paragraph_length: Maximum words per paragraph chunk
            
        Returns:
            List of chunk dictionaries
        """
        if not text or not text.strip():
            return []
        
        max_length = max_paragraph_length or self.chunk_size
        paragraphs = text.split('\n\n')
        chunks = []
        chunk_index = 0
        
        current_chunk = []
        current_length = 0
        
        for para_idx, paragraph in enumerate(paragraphs):
            para_words = paragraph.split()
            para_length = len(para_words)
            
            # If paragraph is too long, split it
            if para_length > max_length:
                # Save current chunk if it has content
                if current_chunk:
                    chunk_text = "\n\n".join(current_chunk)
                    chunk_metadata = {
                        "chunk_index": chunk_index,
                        "type": "paragraph_group"
                    }
                    if metadata:
                        chunk_metadata.update(metadata)
                    
                    chunks.append({
                        "content": chunk_text,
                        "metadata": chunk_metadata
                    })
                    chunk_index += 1
                    current_chunk = []
                    current_length = 0
                
                # Split long paragraph using word-based chunking
                long_para_chunks = self.chunk_text(paragraph, metadata)
                chunks.extend(long_para_chunks)
                chunk_index += len(long_para_chunks)
                
            # If adding this paragraph exceeds max_length, save current chunk
            elif current_length + para_length > max_length and current_chunk:
                chunk_text = "\n\n".join(current_chunk)
                chunk_metadata = {
                    "chunk_index": chunk_index,
                    "type": "paragraph_group"
                }
                if metadata:
                    chunk_metadata.update(metadata)
                
                chunks.append({
                    "content": chunk_text,
                    "metadata": chunk_metadata
                })
                chunk_index += 1
                current_chunk = [paragraph]
                current_length = para_length
            
            # Add paragraph to current chunk
            else:
                current_chunk.append(paragraph)
                current_length += para_length
        
        # Add remaining chunk
        if current_chunk:
            chunk_text = "\n\n".join(current_chunk)
            chunk_metadata = {
                "chunk_index": chunk_index,
                "type": "paragraph_group"
            }
            if metadata:
                chunk_metadata.update(metadata)
            
            chunks.append({
                "content": chunk_text,
                "metadata": chunk_metadata
            })
        
        return chunks

