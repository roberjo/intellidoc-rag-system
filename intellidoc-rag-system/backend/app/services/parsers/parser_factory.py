"""Parser factory for selecting appropriate document parser."""

from typing import Dict, Any
from app.services.parsers.base import BaseParser
from app.services.parsers.pdf_parser import PDFParser
from app.services.parsers.docx_parser import DOCXParser
from app.services.parsers.text_parser import TextParser
from app.services.parsers.html_parser import HTMLParser


class ParserFactory:
    """Factory class for creating appropriate document parsers."""
    
    # Register all available parsers
    _parsers = [
        PDFParser(),
        DOCXParser(),
        TextParser(),
        HTMLParser()
    ]
    
    @classmethod
    def get_parser(cls, filename: str) -> BaseParser:
        """
        Get appropriate parser for the given filename.
        
        Args:
            filename: Name of the file to parse
            
        Returns:
            Parser instance
            
        Raises:
            ValueError: If no parser supports the file type
        """
        # Extract file extension
        file_extension = "." + filename.rsplit(".", 1)[-1] if "." in filename else ""
        
        # Find matching parser
        for parser in cls._parsers:
            if parser.supports_file_type(file_extension):
                return parser
        
        raise ValueError(f"No parser available for file type: {file_extension}")
    
    @classmethod
    def parse_document(cls, file_content: bytes, filename: str) -> Dict[str, Any]:
        """
        Parse document using appropriate parser.
        
        Args:
            file_content: Raw file content
            filename: Original filename
            
        Returns:
            Dictionary with extracted text and metadata
        """
        parser = cls.get_parser(filename)
        return parser.parse(file_content, filename)
    
    @classmethod
    def supported_extensions(cls) -> list[str]:
        """
        Get list of all supported file extensions.
        
        Returns:
            List of supported extensions
        """
        extensions = []
        for parser in cls._parsers:
            # Get extensions from each parser
            for ext in [".pdf", ".docx", ".txt", ".md", ".markdown", ".html", ".htm"]:
                if parser.supports_file_type(ext) and ext not in extensions:
                    extensions.append(ext)
        return extensions

