"""Plain text and Markdown parser."""

from typing import Dict, Any
import markdown
from app.services.parsers.base import BaseParser


class TextParser(BaseParser):
    """Parser for plain text and Markdown files."""
    
    def parse(self, file_content: bytes, filename: str) -> Dict[str, Any]:
        """
        Parse text or Markdown document.
        
        Args:
            file_content: Raw file content
            filename: Original filename
            
        Returns:
            Dictionary with extracted text and metadata
        """
        try:
            # Decode text content
            text = file_content.decode('utf-8', errors='ignore')
            
            # Determine if it's markdown
            is_markdown = filename.lower().endswith('.md')
            
            metadata = {
                "filename": filename,
                "format": "markdown" if is_markdown else "plain_text",
                "line_count": len(text.split('\n'))
            }
            
            # For markdown, we can extract additional structure
            if is_markdown:
                # Parse markdown to HTML to extract structure
                html = markdown.markdown(text, extensions=['meta', 'toc'])
                metadata["has_structure"] = True
            
            return {
                "text": text,
                "metadata": metadata
            }
        except Exception as e:
            raise ValueError(f"Failed to parse text file: {str(e)}")
    
    def supports_file_type(self, file_extension: str) -> bool:
        """Check if parser supports text or markdown files."""
        return file_extension.lower() in [".txt", ".md", ".markdown"]

