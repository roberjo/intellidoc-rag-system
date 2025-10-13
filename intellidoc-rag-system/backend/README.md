# IntelliDoc Backend

FastAPI backend for the IntelliDoc RAG system.

## Features

- 🔐 JWT-based authentication
- 📄 Multi-format document parsing (PDF, DOCX, TXT, HTML, MD)
- 🔍 Vector-based semantic search with Chroma
- 💬 RAG pipeline with mock LLM (OpenAI/Anthropic integration ready)
- 📊 PostgreSQL for structured data
- ✅ Comprehensive test coverage

## Setup

### Prerequisites

- Python 3.11+
- PostgreSQL database

### Installation

1. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure environment:
```bash
cp .env.example .env
# Edit .env with your configuration
```

4. Initialize database:
```bash
# Make sure PostgreSQL is running
# Create database: createdb intellidoc
alembic upgrade head
```

### Running

Start the development server:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

API documentation available at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Testing

Run tests:
```bash
pytest
```

Run with coverage:
```bash
pytest --cov=app --cov-report=html
```

## API Endpoints

### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login and get JWT token
- `GET /auth/me` - Get current user info
- `POST /auth/refresh` - Refresh JWT token

### Documents
- `POST /documents/upload` - Upload and process document
- `GET /documents` - List user documents
- `GET /documents/{id}` - Get document details
- `DELETE /documents/{id}` - Delete document

### Query
- `POST /query` - Execute RAG query
- `POST /query/stream` - Execute streaming RAG query

### Health
- `GET /health/` - Basic health check
- `GET /health/db` - Database health check
- `GET /health/vector` - Vector store health check

## Project Structure

```
backend/
├── app/
│   ├── auth/              # Authentication logic
│   ├── models/            # SQLAlchemy models
│   ├── routes/            # API endpoints
│   ├── schemas/           # Pydantic schemas
│   ├── services/          # Business logic
│   │   ├── parsers/       # Document parsers
│   │   ├── chunking.py    # Text chunking
│   │   ├── embeddings.py  # Embedding generation
│   │   ├── vector_store.py # Vector database
│   │   ├── llm_mock.py    # Mock LLM service
│   │   └── rag.py         # RAG pipeline
│   ├── config.py          # Configuration
│   └── main.py            # FastAPI app
├── migrations/            # Alembic migrations
├── tests/                 # Test suite
└── requirements.txt       # Dependencies
```

## Configuration

Key environment variables (see `.env.example`):

- `DATABASE_URL` - PostgreSQL connection string
- `VECTOR_DB_PATH` - Path for Chroma vector database
- `JWT_SECRET_KEY` - Secret key for JWT tokens
- `MOCK_MODE` - Use mock LLM (true/false)
- `OPENAI_API_KEY` - OpenAI API key (when not in mock mode)

## Mock Mode

By default, the system runs in mock mode without requiring external LLM APIs. The mock LLM:
- Generates deterministic embeddings based on text content
- Creates rule-based responses from retrieved context
- Simulates streaming responses
- Perfect for development and testing

To use real LLM APIs, set `MOCK_MODE=false` and provide API keys.

