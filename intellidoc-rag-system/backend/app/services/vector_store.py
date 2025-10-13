"""Vector store service using Chroma."""

import os
from typing import List, Dict, Any, Optional
import chromadb
from chromadb.config import Settings as ChromaSettings
from app.config import settings


class VectorStore:
    """Service for managing vector database operations with Chroma."""
    
    def __init__(self):
        """Initialize Chroma vector store."""
        # Ensure data directory exists
        os.makedirs(settings.VECTOR_DB_PATH, exist_ok=True)
        
        # Initialize Chroma client with persistent storage
        self.client = chromadb.Client(ChromaSettings(
            chroma_db_impl="duckdb+parquet",
            persist_directory=settings.VECTOR_DB_PATH
        ))
    
    def get_or_create_collection(self, user_id: int) -> chromadb.Collection:
        """
        Get or create a collection for a specific user.
        
        Args:
            user_id: User ID
            
        Returns:
            Chroma collection
        """
        collection_name = f"user_{user_id}_documents"
        
        try:
            collection = self.client.get_collection(name=collection_name)
        except Exception:
            collection = self.client.create_collection(
                name=collection_name,
                metadata={"user_id": user_id}
            )
        
        return collection
    
    def add_chunks(
        self,
        user_id: int,
        chunks: List[Dict[str, Any]],
        embeddings: List[List[float]],
        document_id: int
    ) -> List[str]:
        """
        Add document chunks to vector store.
        
        Args:
            user_id: User ID
            chunks: List of chunk dictionaries with content and metadata
            embeddings: List of embedding vectors
            document_id: Document ID from database
            
        Returns:
            List of vector IDs
        """
        collection = self.get_or_create_collection(user_id)
        
        # Prepare data for Chroma
        ids = []
        documents = []
        metadatas = []
        
        for idx, (chunk, embedding) in enumerate(zip(chunks, embeddings)):
            chunk_id = f"doc_{document_id}_chunk_{idx}"
            ids.append(chunk_id)
            documents.append(chunk["content"])
            
            # Prepare metadata
            metadata = chunk.get("metadata", {}).copy()
            metadata["document_id"] = document_id
            metadata["chunk_index"] = idx
            metadatas.append(metadata)
        
        # Add to collection
        collection.add(
            ids=ids,
            documents=documents,
            embeddings=embeddings,
            metadatas=metadatas
        )
        
        return ids
    
    def search(
        self,
        user_id: int,
        query_embedding: List[float],
        top_k: int = None,
        filter_metadata: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Search for similar chunks in vector store.
        
        Args:
            user_id: User ID
            query_embedding: Query embedding vector
            top_k: Number of results to return
            filter_metadata: Optional metadata filters
            
        Returns:
            Dictionary with search results
        """
        collection = self.get_or_create_collection(user_id)
        k = top_k or settings.TOP_K_RESULTS
        
        # Perform similarity search
        results = collection.query(
            query_embeddings=[query_embedding],
            n_results=k,
            where=filter_metadata
        )
        
        # Format results
        formatted_results = {
            "chunks": [],
            "distances": results["distances"][0] if results["distances"] else [],
            "metadatas": results["metadatas"][0] if results["metadatas"] else []
        }
        
        if results["documents"]:
            for doc, metadata, distance in zip(
                results["documents"][0],
                results["metadatas"][0],
                results["distances"][0]
            ):
                # Convert distance to similarity score (Chroma uses L2 distance)
                # Similarity = 1 / (1 + distance)
                similarity = 1.0 / (1.0 + distance)
                
                formatted_results["chunks"].append({
                    "content": doc,
                    "metadata": metadata,
                    "similarity": similarity,
                    "distance": distance
                })
        
        return formatted_results
    
    def delete_document(self, user_id: int, document_id: int):
        """
        Delete all chunks for a document.
        
        Args:
            user_id: User ID
            document_id: Document ID
        """
        collection = self.get_or_create_collection(user_id)
        
        # Get all chunks for this document
        results = collection.get(
            where={"document_id": document_id}
        )
        
        if results["ids"]:
            collection.delete(ids=results["ids"])
    
    def delete_collection(self, user_id: int):
        """
        Delete entire collection for a user.
        
        Args:
            user_id: User ID
        """
        collection_name = f"user_{user_id}_documents"
        try:
            self.client.delete_collection(name=collection_name)
        except Exception:
            pass  # Collection doesn't exist
    
    def get_stats(self, user_id: int) -> Dict[str, Any]:
        """
        Get statistics about user's vector store.
        
        Args:
            user_id: User ID
            
        Returns:
            Dictionary with statistics
        """
        try:
            collection = self.get_or_create_collection(user_id)
            count = collection.count()
            
            return {
                "collection_name": f"user_{user_id}_documents",
                "chunk_count": count,
                "exists": True
            }
        except Exception as e:
            return {
                "collection_name": f"user_{user_id}_documents",
                "chunk_count": 0,
                "exists": False,
                "error": str(e)
            }


# Singleton instance
_vector_store = None


def get_vector_store() -> VectorStore:
    """
    Get singleton vector store instance.
    
    Returns:
        VectorStore instance
    """
    global _vector_store
    if _vector_store is None:
        _vector_store = VectorStore()
    return _vector_store

