#!/usr/bin/env python3
"""
Database initialization script for IntelliDoc RAG System
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from backend.app.models.database import init_db, engine
from backend.app.config import settings

def main():
    """Initialize database tables."""
    print("🗄️  IntelliDoc Database Initialization")
    print("=" * 50)
    print(f"Database URL: {settings.DATABASE_URL}")
    print()
    
    try:
        print("Creating database tables...")
        init_db()
        print("✅ Database tables created successfully!")
        print()
        print("Tables created:")
        print("  - users")
        print("  - documents")
        print("  - chunks")
        print("  - query_logs")
        print()
        print("You can now start the application!")
        
    except Exception as e:
        print(f"❌ Error initializing database: {e}")
        print()
        print("Troubleshooting:")
        print("1. Make sure PostgreSQL is running")
        print("2. Verify DATABASE_URL in backend/.env")
        print("3. Ensure database exists: createdb intellidoc")
        sys.exit(1)

if __name__ == "__main__":
    main()

