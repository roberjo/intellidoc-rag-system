"""Health check routes."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.models.database import get_db
from app.services.vector_store import get_vector_store
from app.config import settings

router = APIRouter()


@router.get("/")
async def health_check():
    """Basic health check endpoint."""
    return {
        "status": "healthy",
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION
    }


@router.get("/db")
async def health_check_db(db: Session = Depends(get_db)):
    """Database health check."""
    try:
        # Try to execute a simple query
        db.execute("SELECT 1")
        return {
            "status": "healthy",
            "database": "connected"
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "database": "disconnected",
            "error": str(e)
        }


@router.get("/vector")
async def health_check_vector():
    """Vector store health check."""
    try:
        vector_store = get_vector_store()
        return {
            "status": "healthy",
            "vector_store": "connected",
            "path": settings.VECTOR_DB_PATH
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "vector_store": "error",
            "error": str(e)
        }

