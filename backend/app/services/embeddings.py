"""Embedding service for text vectorization."""

import hashlib
from typing import List
import numpy as np
from app.config import settings


class EmbeddingService:
    """Service for generating text embeddings."""
    
    def __init__(self, dimension: int = 768):
        """
        Initialize embedding service.
        
        Args:
            dimension: Dimension of embedding vectors
        """
        self.dimension = dimension
        self.mock_mode = settings.MOCK_MODE
    
    def embed_text(self, text: str) -> List[float]:
        """
        Generate embedding for a single text.
        
        Args:
            text: Text to embed
            
        Returns:
            Embedding vector as list of floats
        """
        if self.mock_mode:
            return self._mock_embed(text)
        else:
            # TODO: Implement real embedding with OpenAI or Anthropic
            return self._mock_embed(text)
    
    def embed_batch(self, texts: List[str]) -> List[List[float]]:
        """
        Generate embeddings for multiple texts.
        
        Args:
            texts: List of texts to embed
            
        Returns:
            List of embedding vectors
        """
        return [self.embed_text(text) for text in texts]
    
    def _mock_embed(self, text: str) -> List[float]:
        """
        Generate deterministic mock embedding based on text content.
        
        Args:
            text: Text to embed
            
        Returns:
            Mock embedding vector
        """
        # Create deterministic vector based on text hash
        text_hash = hashlib.sha256(text.encode()).hexdigest()
        
        # Use hash to seed random number generator
        seed = int(text_hash[:8], 16)
        rng = np.random.RandomState(seed)
        
        # Generate normalized random vector
        vector = rng.randn(self.dimension)
        
        # Add some structure based on text features
        # This makes the mock embeddings somewhat meaningful
        word_count = len(text.split())
        char_count = len(text)
        
        # Adjust first few dimensions based on text features
        if word_count > 0:
            vector[0] += np.log1p(word_count) * 0.1
        if char_count > 0:
            vector[1] += np.log1p(char_count) * 0.1
        
        # Normalize to unit vector
        norm = np.linalg.norm(vector)
        if norm > 0:
            vector = vector / norm
        
        return vector.tolist()
    
    def similarity(self, vec1: List[float], vec2: List[float]) -> float:
        """
        Calculate cosine similarity between two vectors.
        
        Args:
            vec1: First vector
            vec2: Second vector
            
        Returns:
            Cosine similarity score
        """
        v1 = np.array(vec1)
        v2 = np.array(vec2)
        
        dot_product = np.dot(v1, v2)
        norm1 = np.linalg.norm(v1)
        norm2 = np.linalg.norm(v2)
        
        if norm1 == 0 or norm2 == 0:
            return 0.0
        
        return float(dot_product / (norm1 * norm2))


# Singleton instance
_embedding_service = None


def get_embedding_service() -> EmbeddingService:
    """
    Get singleton embedding service instance.
    
    Returns:
        EmbeddingService instance
    """
    global _embedding_service
    if _embedding_service is None:
        _embedding_service = EmbeddingService()
    return _embedding_service

