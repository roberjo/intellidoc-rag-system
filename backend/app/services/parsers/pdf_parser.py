"""PDF document parser."""

import io
from typing import Dict, Any
from PyPDF2 import PdfReader
from app.services.parsers.base import BaseParser


class PDFParser(BaseParser):
    """Parser for PDF documents."""
    
    def parse(self, file_content: bytes, filename: str) -> Dict[str, Any]:
        """
        Parse PDF document.
        
        Args:
            file_content: Raw PDF file content
            filename: Original filename
            
        Returns:
            Dictionary with extracted text and metadata
        """
        try:
            pdf_file = io.BytesIO(file_content)
            reader = PdfReader(pdf_file)
            
            # Extract text from all pages
            text_parts = []
            for page_num, page in enumerate(reader.pages, start=1):
                text = page.extract_text()
                if text.strip():
                    text_parts.append(text)
            
            full_text = "\n\n".join(text_parts)
            
            # Extract metadata
            metadata = {
                "page_count": len(reader.pages),
                "filename": filename
            }
            
            # Add PDF metadata if available
            if reader.metadata:
                if reader.metadata.title:
                    metadata["title"] = reader.metadata.title
                if reader.metadata.author:
                    metadata["author"] = reader.metadata.author
                if reader.metadata.subject:
                    metadata["subject"] = reader.metadata.subject
                if reader.metadata.creator:
                    metadata["creator"] = reader.metadata.creator
            
            return {
                "text": full_text,
                "metadata": metadata
            }
        except Exception as e:
            raise ValueError(f"Failed to parse PDF: {str(e)}")
    
    def supports_file_type(self, file_extension: str) -> bool:
        """Check if parser supports PDF files."""
        return file_extension.lower() == ".pdf"

