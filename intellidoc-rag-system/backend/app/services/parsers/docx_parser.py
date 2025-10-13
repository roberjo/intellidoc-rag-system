"""DOCX document parser."""

import io
from typing import Dict, Any
from docx import Document
from app.services.parsers.base import BaseParser


class DOCXParser(BaseParser):
    """Parser for DOCX documents."""
    
    def parse(self, file_content: bytes, filename: str) -> Dict[str, Any]:
        """
        Parse DOCX document.
        
        Args:
            file_content: Raw DOCX file content
            filename: Original filename
            
        Returns:
            Dictionary with extracted text and metadata
        """
        try:
            docx_file = io.BytesIO(file_content)
            document = Document(docx_file)
            
            # Extract text from paragraphs
            text_parts = []
            for paragraph in document.paragraphs:
                if paragraph.text.strip():
                    text_parts.append(paragraph.text)
            
            # Extract text from tables
            for table in document.tables:
                for row in table.rows:
                    row_text = " | ".join(cell.text.strip() for cell in row.cells)
                    if row_text.strip():
                        text_parts.append(row_text)
            
            full_text = "\n\n".join(text_parts)
            
            # Extract metadata
            metadata = {
                "paragraph_count": len(document.paragraphs),
                "table_count": len(document.tables),
                "filename": filename
            }
            
            # Add core properties if available
            core_props = document.core_properties
            if core_props.title:
                metadata["title"] = core_props.title
            if core_props.author:
                metadata["author"] = core_props.author
            if core_props.subject:
                metadata["subject"] = core_props.subject
            if core_props.keywords:
                metadata["keywords"] = core_props.keywords
            
            return {
                "text": full_text,
                "metadata": metadata
            }
        except Exception as e:
            raise ValueError(f"Failed to parse DOCX: {str(e)}")
    
    def supports_file_type(self, file_extension: str) -> bool:
        """Check if parser supports DOCX files."""
        return file_extension.lower() == ".docx"

