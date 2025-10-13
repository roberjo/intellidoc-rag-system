"""Base parser abstract class."""

from abc import ABC, abstractmethod
from typing import Dict, Any


class BaseParser(ABC):
    """Abstract base class for document parsers."""
    
    @abstractmethod
    def parse(self, file_content: bytes, filename: str) -> Dict[str, Any]:
        """
        Parse document content.
        
        Args:
            file_content: Raw file content as bytes
            filename: Original filename
            
        Returns:
            Dictionary with 'text' and 'metadata' keys
        """
        pass
    
    @abstractmethod
    def supports_file_type(self, file_extension: str) -> bool:
        """
        Check if parser supports the given file type.
        
        Args:
            file_extension: File extension (e.g., '.pdf')
            
        Returns:
            True if parser supports the file type
        """
        pass

