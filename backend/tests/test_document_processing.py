"""Document processing tests."""

import pytest
from app.services.parsers import ParserFactory
from app.services.chunking import TextChunker
from app.services.embeddings import get_embedding_service


def test_text_parser():
    """Test text file parsing."""
    content = b"This is a test document.\nIt has multiple lines.\n"
    result = ParserFactory.parse_document(content, "test.txt")
    
    assert "text" in result
    assert "metadata" in result
    assert len(result["text"]) > 0


def test_markdown_parser():
    """Test markdown file parsing."""
    content = b"# Header\n\nThis is **bold** text.\n"
    result = ParserFactory.parse_document(content, "test.md")
    
    assert "text" in result
    assert "metadata" in result
    assert "# Header" in result["text"]


def test_unsupported_file_type():
    """Test parsing unsupported file type."""
    content = b"test content"
    
    with pytest.raises(ValueError, match="No parser available"):
        ParserFactory.parse_document(content, "test.xyz")


def test_text_chunking():
    """Test text chunking."""
    text = " ".join([f"word{i}" for i in range(100)])
    chunker = TextChunker(chunk_size=20, chunk_overlap=5)
    
    chunks = chunker.chunk_text(text)
    
    assert len(chunks) > 1
    assert all("content" in chunk for chunk in chunks)
    assert all("metadata" in chunk for chunk in chunks)


def test_paragraph_chunking():
    """Test paragraph-based chunking."""
    text = "First paragraph.\n\nSecond paragraph.\n\nThird paragraph."
    chunker = TextChunker(chunk_size=10, chunk_overlap=2)
    
    chunks = chunker.chunk_by_paragraphs(text)
    
    assert len(chunks) > 0
    assert all("content" in chunk for chunk in chunks)


def test_embedding_generation():
    """Test embedding generation."""
    embedding_service = get_embedding_service()
    
    text = "This is a test sentence."
    embedding = embedding_service.embed_text(text)
    
    assert isinstance(embedding, list)
    assert len(embedding) == 768  # Default dimension
    assert all(isinstance(x, float) for x in embedding)


def test_embedding_consistency():
    """Test that same text produces same embedding."""
    embedding_service = get_embedding_service()
    
    text = "Test consistency"
    embedding1 = embedding_service.embed_text(text)
    embedding2 = embedding_service.embed_text(text)
    
    assert embedding1 == embedding2


def test_embedding_batch():
    """Test batch embedding generation."""
    embedding_service = get_embedding_service()
    
    texts = ["First text", "Second text", "Third text"]
    embeddings = embedding_service.embed_batch(texts)
    
    assert len(embeddings) == len(texts)
    assert all(len(emb) == 768 for emb in embeddings)


def test_embedding_similarity():
    """Test similarity calculation."""
    embedding_service = get_embedding_service()
    
    text1 = "Hello world"
    text2 = "Hello world"
    text3 = "Goodbye universe"
    
    emb1 = embedding_service.embed_text(text1)
    emb2 = embedding_service.embed_text(text2)
    emb3 = embedding_service.embed_text(text3)
    
    # Same text should have similarity of 1.0
    sim_same = embedding_service.similarity(emb1, emb2)
    assert abs(sim_same - 1.0) < 0.01
    
    # Different text should have lower similarity
    sim_diff = embedding_service.similarity(emb1, emb3)
    assert sim_diff < 0.99

