# IntelliDoc: Enterprise RAG System

An intelligent document processing system that uses Retrieval Augmented Generation (RAG) to provide accurate, contextual responses with source citations from your document collection.

## Features

- 📄 **Multi-format Document Support**: PDF, DOCX, TXT, HTML, Markdown
- 🔍 **Intelligent Search**: Vector-based semantic search with similarity scoring
- 💬 **Contextual AI Responses**: Mock LLM for testing (OpenAI/Anthropic ready)
- 🔐 **Enterprise Security**: JWT authentication, user access control, audit logging
- 📊 **Document Management**: Metadata extraction, chunking, and organization
- 🚀 **Production Ready**: FastAPI backend, React frontend, PostgreSQL, Chroma vector DB

## Quick Start

### Prerequisites
- Python 3.11+
- Node.js 18+
- PostgreSQL database

### Setup

#### 1. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your database URL and other settings

# Initialize database
# Make sure PostgreSQL is running and database exists
python -c "from app.models.database import init_db; init_db()"

# Start backend server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be available at:
- API: http://localhost:8000
- Swagger Docs: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

#### 2. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Configure environment
cp .env.example .env
# Edit .env with API URL (default: http://localhost:8000)

# Start frontend
npm start
```

Frontend will be available at: http://localhost:3000

### Database Setup

Create PostgreSQL database:

```bash
# Using psql
createdb intellidoc

# Or using SQL
psql -U postgres -c "CREATE DATABASE intellidoc;"
```

Update `DATABASE_URL` in `backend/.env`:
```
DATABASE_URL=postgresql://yourusername:yourpassword@localhost:5432/intellidoc
```

## Usage

1. **Register/Login**: Create an account at http://localhost:3000/login

2. **Upload Documents**: Go to Documents page and upload your files
   - Supported formats: PDF, DOCX, TXT, HTML, MD
   - Maximum file size: 50MB

3. **Ask Questions**: Use the Chat interface to query your documents
   - Natural language queries
   - Responses include source citations
   - Confidence scores and metadata

4. **Manage Documents**: View, track, and delete documents from the Documents page

## Architecture

```
┌─────────────────┐    ┌──────────────┐    ┌─────────────┐
│   React Frontend│    │  FastAPI     │    │  Vector DB  │
│                 │───▶│  Backend     │───▶│  (Chroma)   │
│   - Chat UI     │    │              │    │             │
│   - Doc Upload  │    │  - Auth      │    │ - Embeddings│
│   - Management  │    │  - RAG API   │    │ - Search    │
└─────────────────┘    │  - Doc Proc  │    └─────────────┘
                       └──────────────┘           │
                              │                   │
                       ┌──────────────┐          │
                       │  PostgreSQL  │          │
                       │              │          │
                       │ - User Data  │          │
                       │ - Metadata   │          │
                       │ - Audit Logs │          │
                       └──────────────┘          │
                              │                   │
                       ┌──────────────┐          │
                       │   Mock LLM   │          │
                       │              │◀─────────┘
                       │ - Rule-based │
                       │ - No API Key │
                       └──────────────┘
```

## Project Structure

```
intellidoc-rag-system/
├── backend/                 # FastAPI backend
│   ├── app/
│   │   ├── auth/           # Authentication
│   │   ├── models/         # Database models
│   │   ├── routes/         # API endpoints
│   │   ├── schemas/        # Pydantic schemas
│   │   ├── services/       # Business logic
│   │   │   ├── parsers/    # Document parsers
│   │   │   ├── chunking.py
│   │   │   ├── embeddings.py
│   │   │   ├── vector_store.py
│   │   │   ├── llm_mock.py
│   │   │   └── rag.py
│   │   ├── config.py
│   │   └── main.py
│   ├── migrations/         # Alembic migrations
│   ├── tests/              # Test suite
│   └── requirements.txt
├── frontend/               # React frontend
│   ├── src/
│   │   ├── components/     # UI components
│   │   ├── pages/          # Page components
│   │   ├── services/       # API services
│   │   ├── App.tsx
│   │   └── index.tsx
│   └── package.json
└── README.md
```

## Configuration

### Backend Environment Variables

See `backend/.env.example` for all options. Key variables:

```env
# Database
DATABASE_URL=postgresql://user:pass@localhost:5432/intellidoc
VECTOR_DB_PATH=./data/chroma

# Security
JWT_SECRET_KEY=your-secret-key-here
JWT_EXPIRE_MINUTES=30

# LLM (Mock mode by default)
MOCK_MODE=true
OPENAI_API_KEY=        # Optional: for real LLM
ANTHROPIC_API_KEY=     # Optional: for real LLM

# Document Processing
MAX_FILE_SIZE=52428800  # 50MB
CHUNK_SIZE=500
CHUNK_OVERLAP=50

# RAG
TOP_K_RESULTS=5
SIMILARITY_THRESHOLD=0.7
```

### Frontend Environment Variables

See `frontend/.env.example`:

```env
REACT_APP_API_URL=http://localhost:8000
```

## Mock Mode

The system runs in **mock mode** by default, which means:
- ✅ No API keys required
- ✅ Fully functional testing
- ✅ Deterministic embeddings
- ✅ Rule-based response generation
- ✅ Perfect for development

To use real LLM APIs:
1. Set `MOCK_MODE=false` in backend `.env`
2. Add your `OPENAI_API_KEY` or `ANTHROPIC_API_KEY`

## API Endpoints

### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login
- `GET /auth/me` - Get current user
- `POST /auth/refresh` - Refresh token

### Documents
- `POST /documents/upload` - Upload document
- `GET /documents` - List documents
- `GET /documents/{id}` - Get document
- `DELETE /documents/{id}` - Delete document

### Query
- `POST /query` - RAG query
- `POST /query/stream` - Streaming query

### Health
- `GET /health/` - Health check
- `GET /health/db` - Database status
- `GET /health/vector` - Vector store status

## Testing

### Backend Tests

```bash
cd backend
pytest
pytest --cov=app  # With coverage
```

### Frontend Tests

```bash
cd frontend
npm test
```

## Development

### Adding New Document Parsers

Create a new parser in `backend/app/services/parsers/`:

```python
from app.services.parsers.base import BaseParser

class MyParser(BaseParser):
    def parse(self, file_content: bytes, filename: str):
        # Your parsing logic
        return {"text": extracted_text, "metadata": {...}}
    
    def supports_file_type(self, file_extension: str):
        return file_extension.lower() == ".myformat"
```

Register in `parser_factory.py`.

### Customizing RAG Pipeline

Modify `backend/app/services/rag.py` to adjust:
- Retrieval strategy
- Chunk reranking
- Response generation
- Context assembly

## Deployment

### Docker (Coming Soon)

Docker Compose configuration for production deployment will be added in future updates.

### Manual Deployment

1. Setup PostgreSQL database
2. Configure environment variables
3. Build frontend: `cd frontend && npm run build`
4. Serve frontend build with nginx or similar
5. Run backend with gunicorn: `gunicorn app.main:app`

## Troubleshooting

### Database Connection Issues

- Verify PostgreSQL is running
- Check DATABASE_URL format
- Ensure database exists: `createdb intellidoc`

### Frontend Can't Connect to Backend

- Verify backend is running on port 8000
- Check REACT_APP_API_URL in frontend/.env
- Check CORS settings in backend config

### Document Upload Fails

- Check file size (max 50MB)
- Verify file type is supported
- Check backend logs for parsing errors

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

MIT License - see LICENSE file for details.

## Support

For issues and questions:
- Check documentation in `/backend/README.md` and `/frontend/README.md`
- Review API documentation at http://localhost:8000/docs
- Open an issue on GitHub
