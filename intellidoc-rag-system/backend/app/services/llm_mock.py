"""Mock LLM service for testing without API keys."""

import random
from typing import List, Dict, Any


class MockLLMService:
    """Mock LLM service for generating responses without external API."""
    
    def __init__(self):
        """Initialize mock LLM service."""
        self.response_templates = [
            "Based on the provided documents, {summary}",
            "According to the sources, {summary}",
            "The documents indicate that {summary}",
            "From the available information, {summary}",
        ]
    
    def generate_response(
        self,
        query: str,
        context_chunks: List[Dict[str, Any]],
        max_length: int = 500
    ) -> Dict[str, Any]:
        """
        Generate a mock response based on query and context.
        
        Args:
            query: User query
            context_chunks: Retrieved context chunks
            max_length: Maximum response length in words
            
        Returns:
            Dictionary with response and metadata
        """
        if not context_chunks:
            return {
                "response": "I don't have enough information to answer that question. Please upload relevant documents first.",
                "sources": [],
                "confidence": 0.0
            }
        
        # Extract key information from chunks
        all_content = " ".join([chunk["content"][:200] for chunk in context_chunks])
        
        # Generate summary (simple extraction of first few sentences)
        summary = self._generate_summary(all_content, query, max_length)
        
        # Select response template
        template = random.choice(self.response_templates)
        response = template.format(summary=summary)
        
        # Prepare sources
        sources = []
        for idx, chunk in enumerate(context_chunks[:3]):  # Top 3 sources
            sources.append({
                "chunk_index": chunk.get("metadata", {}).get("chunk_index", idx),
                "document_id": chunk.get("metadata", {}).get("document_id"),
                "content": chunk["content"][:150] + "..." if len(chunk["content"]) > 150 else chunk["content"],
                "similarity": chunk.get("similarity", 0.0)
            })
        
        # Calculate mock confidence based on similarity scores
        avg_similarity = sum(c.get("similarity", 0) for c in context_chunks) / len(context_chunks)
        confidence = min(avg_similarity * 1.2, 1.0)  # Scale up slightly
        
        return {
            "response": response,
            "sources": sources,
            "confidence": confidence,
            "model": "mock-llm-v1"
        }
    
    def _generate_summary(self, content: str, query: str, max_length: int) -> str:
        """
        Generate a simple summary from content.
        
        Args:
            content: Context content
            query: User query
            max_length: Maximum summary length
            
        Returns:
            Summary text
        """
        # Split into sentences (simple approach)
        sentences = []
        for s in content.split('.'):
            s = s.strip()
            if s and len(s) > 10:
                sentences.append(s + '.')
        
        if not sentences:
            return "the available information doesn't provide a clear answer"
        
        # Find sentences that contain query keywords
        query_words = set(query.lower().split())
        relevant_sentences = []
        
        for sentence in sentences:
            sentence_words = set(sentence.lower().split())
            overlap = len(query_words & sentence_words)
            if overlap > 0:
                relevant_sentences.append((overlap, sentence))
        
        # Sort by relevance and take top sentences
        relevant_sentences.sort(reverse=True, key=lambda x: x[0])
        
        # Build summary
        summary_parts = []
        word_count = 0
        
        for _, sentence in relevant_sentences:
            sentence_words = len(sentence.split())
            if word_count + sentence_words <= max_length:
                summary_parts.append(sentence)
                word_count += sentence_words
            else:
                break
        
        if not summary_parts:
            # Fallback to first few sentences
            summary_parts = [s for s in sentences[:2]]
        
        summary = " ".join(summary_parts)
        
        # Truncate if still too long
        words = summary.split()
        if len(words) > max_length:
            summary = " ".join(words[:max_length]) + "..."
        
        return summary or "the information is available in the documents"
    
    def stream_response(
        self,
        query: str,
        context_chunks: List[Dict[str, Any]]
    ):
        """
        Simulate streaming response generation.
        
        Args:
            query: User query
            context_chunks: Retrieved context chunks
            
        Yields:
            Response chunks
        """
        result = self.generate_response(query, context_chunks)
        response_text = result["response"]
        
        # Split into words and yield progressively
        words = response_text.split()
        chunk_size = 5  # Words per chunk
        
        for i in range(0, len(words), chunk_size):
            chunk = " ".join(words[i:i + chunk_size])
            yield {
                "type": "text",
                "content": chunk + " "
            }
        
        # Yield sources at the end
        yield {
            "type": "sources",
            "content": result["sources"]
        }
        
        yield {
            "type": "metadata",
            "content": {
                "confidence": result["confidence"],
                "model": result["model"]
            }
        }


# Singleton instance
_llm_service = None


def get_llm_service() -> MockLLMService:
    """
    Get singleton mock LLM service instance.
    
    Returns:
        MockLLMService instance
    """
    global _llm_service
    if _llm_service is None:
        _llm_service = MockLLMService()
    return _llm_service

