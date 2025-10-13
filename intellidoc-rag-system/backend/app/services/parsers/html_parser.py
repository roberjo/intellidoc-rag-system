"""HTML document parser."""

from typing import Dict, Any
from bs4 import BeautifulSoup
from app.services.parsers.base import BaseParser


class HTMLParser(BaseParser):
    """Parser for HTML documents."""
    
    def parse(self, file_content: bytes, filename: str) -> Dict[str, Any]:
        """
        Parse HTML document.
        
        Args:
            file_content: Raw HTML file content
            filename: Original filename
            
        Returns:
            Dictionary with extracted text and metadata
        """
        try:
            # Decode HTML content
            html = file_content.decode('utf-8', errors='ignore')
            
            # Parse with BeautifulSoup
            soup = BeautifulSoup(html, 'lxml')
            
            # Remove script and style elements
            for script in soup(["script", "style"]):
                script.decompose()
            
            # Extract text
            text = soup.get_text(separator='\n', strip=True)
            
            # Extract metadata
            metadata = {
                "filename": filename,
                "format": "html"
            }
            
            # Extract HTML metadata
            if soup.title:
                metadata["title"] = soup.title.string
            
            # Extract meta tags
            meta_description = soup.find("meta", attrs={"name": "description"})
            if meta_description and meta_description.get("content"):
                metadata["description"] = meta_description.get("content")
            
            meta_author = soup.find("meta", attrs={"name": "author"})
            if meta_author and meta_author.get("content"):
                metadata["author"] = meta_author.get("content")
            
            meta_keywords = soup.find("meta", attrs={"name": "keywords"})
            if meta_keywords and meta_keywords.get("content"):
                metadata["keywords"] = meta_keywords.get("content")
            
            return {
                "text": text,
                "metadata": metadata
            }
        except Exception as e:
            raise ValueError(f"Failed to parse HTML: {str(e)}")
    
    def supports_file_type(self, file_extension: str) -> bool:
        """Check if parser supports HTML files."""
        return file_extension.lower() in [".html", ".htm"]

