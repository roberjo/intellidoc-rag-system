"""Query log model for audit trail."""

from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.models.database import Base


class QueryLog(Base):
    """Query log model for tracking user queries and responses."""
    
    __tablename__ = "query_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    query = Column(Text, nullable=False)
    response = Column(Text, nullable=False)
    sources = Column(JSON, default=[])  # List of source document IDs and chunks
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
    response_time = Column(Integer, nullable=True)  # Response time in milliseconds
    
    # Relationships
    user = relationship("User", back_populates="query_logs")
    
    def __repr__(self):
        return f"<QueryLog(id={self.id}, user_id={self.user_id}, timestamp={self.timestamp})>"

