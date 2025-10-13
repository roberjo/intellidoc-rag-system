# IntelliDoc: Enterprise RAG System

An intelligent document processing system that uses Retrieval Augmented Generation (RAG) to provide accurate, contextual responses with source citations from your document collection.

## Features

- 📄 **Multi-format Document Support**: PDF, DOCX, TXT, HTML, Markdown
- 🔍 **Intelligent Search**: Vector-based semantic search with similarity scoring
- 💬 **Contextual AI Responses**: GPT-powered responses with source citations
- 🔐 **Enterprise Security**: User authentication, access control, and audit logging
- 📊 **Document Management**: Version control, metadata extraction, and organization
- 🚀 **Production Ready**: Docker deployment, monitoring, and API rate limiting

## Quick Start

### Prerequisites
- Docker and Docker Compose
- Node.js 18+ (for local development)
- Python 3.11+ (for local development)

### Environment Setup
```bash
# Clone the repository
git clone <repository-url>
cd intellidoc-rag-system

# Copy environment file
cp .env.example .env

# Update .env with your API keys and configuration
```

### Run with Docker
```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

### Local Development
```bash
# Backend
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload

# Frontend (new terminal)
cd frontend
npm install
npm start
```

## API Documentation

Once running, access the interactive API documentation at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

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
                       │   LLM API    │          │
                       │              │◀─────────┘
                       │ - OpenAI     │
                       │ - Anthropic  │
                       └──────────────┘
```

## Configuration

Key environment variables:

```env
# API Keys
OPENAI_API_KEY=your_openai_api_key
ANTHROPIC_API_KEY=your_anthropic_api_key

# Database
DATABASE_URL=postgresql://user:pass@localhost:5432/intellidoc
VECTOR_DB_PATH=./data/chroma

# Security
JWT_SECRET_KEY=your_secret_key
JWT_ALGORITHM=HS256
JWT_EXPIRE_MINUTES=30

# Application
API_HOST=0.0.0.0
API_PORT=8000
FRONTEND_URL=http://localhost:3000
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

MIT License - see LICENSE file for details.
