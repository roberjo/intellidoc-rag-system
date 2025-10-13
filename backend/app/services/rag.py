"""RAG (Retrieval Augmented Generation) service."""

from typing import List, Dict, Any, Optional
from app.services.vector_store import get_vector_store
from app.services.embeddings import get_embedding_service
from app.services.llm_mock import get_llm_service
from app.config import settings


class RAGService:
    """Service for RAG pipeline: retrieval + generation."""
    
    def __init__(self):
        """Initialize RAG service with dependencies."""
        self.vector_store = get_vector_store()
        self.embedding_service = get_embedding_service()
        self.llm_service = get_llm_service()
    
    def query(
        self,
        user_id: int,
        query_text: str,
        top_k: int = None,
        similarity_threshold: float = None,
        filter_metadata: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Execute RAG query: retrieve relevant chunks and generate response.
        
        Args:
            user_id: User ID
            query_text: User's query text
            top_k: Number of chunks to retrieve
            similarity_threshold: Minimum similarity threshold
            filter_metadata: Optional metadata filters
            
        Returns:
            Dictionary with response and sources
        """
        # Step 1: Generate query embedding
        query_embedding = self.embedding_service.embed_text(query_text)
        
        # Step 2: Retrieve relevant chunks
        k = top_k or settings.TOP_K_RESULTS
        threshold = similarity_threshold or settings.SIMILARITY_THRESHOLD
        
        search_results = self.vector_store.search(
            user_id=user_id,
            query_embedding=query_embedding,
            top_k=k,
            filter_metadata=filter_metadata
        )
        
        # Step 3: Filter by similarity threshold
        filtered_chunks = [
            chunk for chunk in search_results["chunks"]
            if chunk["similarity"] >= threshold
        ]
        
        # Step 4: Generate response using LLM
        response_data = self.llm_service.generate_response(
            query=query_text,
            context_chunks=filtered_chunks
        )
        
        # Step 5: Format final response
        return {
            "query": query_text,
            "response": response_data["response"],
            "sources": response_data["sources"],
            "metadata": {
                "chunks_retrieved": len(search_results["chunks"]),
                "chunks_used": len(filtered_chunks),
                "confidence": response_data["confidence"],
                "model": response_data["model"],
                "threshold": threshold
            }
        }
    
    def stream_query(
        self,
        user_id: int,
        query_text: str,
        top_k: int = None,
        similarity_threshold: float = None
    ):
        """
        Execute streaming RAG query.
        
        Args:
            user_id: User ID
            query_text: User's query text
            top_k: Number of chunks to retrieve
            similarity_threshold: Minimum similarity threshold
            
        Yields:
            Response chunks
        """
        # Step 1: Generate query embedding
        query_embedding = self.embedding_service.embed_text(query_text)
        
        # Step 2: Retrieve relevant chunks
        k = top_k or settings.TOP_K_RESULTS
        threshold = similarity_threshold or settings.SIMILARITY_THRESHOLD
        
        search_results = self.vector_store.search(
            user_id=user_id,
            query_embedding=query_embedding,
            top_k=k
        )
        
        # Step 3: Filter by similarity threshold
        filtered_chunks = [
            chunk for chunk in search_results["chunks"]
            if chunk["similarity"] >= threshold
        ]
        
        # Step 4: Stream response
        for chunk in self.llm_service.stream_response(query_text, filtered_chunks):
            yield chunk
    
    def rerank_chunks(
        self,
        query_text: str,
        chunks: List[Dict[str, Any]]
    ) -> List[Dict[str, Any]]:
        """
        Rerank retrieved chunks for better relevance (optional enhancement).
        
        Args:
            query_text: User query
            chunks: Retrieved chunks
            
        Returns:
            Reranked chunks
        """
        # Simple reranking based on keyword overlap
        query_words = set(query_text.lower().split())
        
        scored_chunks = []
        for chunk in chunks:
            content = chunk["content"].lower()
            content_words = set(content.split())
            
            # Calculate keyword overlap
            overlap = len(query_words & content_words)
            
            # Combine with similarity score
            combined_score = chunk["similarity"] * 0.7 + (overlap / len(query_words)) * 0.3
            
            scored_chunks.append((combined_score, chunk))
        
        # Sort by combined score
        scored_chunks.sort(reverse=True, key=lambda x: x[0])
        
        return [chunk for _, chunk in scored_chunks]


# Singleton instance
_rag_service = None


def get_rag_service() -> RAGService:
    """
    Get singleton RAG service instance.
    
    Returns:
        RAGService instance
    """
    global _rag_service
    if _rag_service is None:
        _rag_service = RAGService()
    return _rag_service

