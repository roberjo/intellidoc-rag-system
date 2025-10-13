# IntelliDoc RAG System - Quick Reference

## 🚀 Start the System

### First Time Setup
```bash
# 1. Create database
createdb intellidoc

# 2. Setup and install
./scripts/setup.sh

# 3. Initialize database
cd backend
source venv/bin/activate
python -c "from app.models.database import init_db; init_db()"
```

### Daily Start
```bash
# Terminal 1: Backend
cd backend
source venv/bin/activate
uvicorn app.main:app --reload

# Terminal 2: Frontend
cd frontend
npm start
```

## 📍 URLs

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🔧 Common Commands

### Backend
```bash
# Activate venv
cd backend && source venv/bin/activate

# Install packages
pip install -r requirements.txt

# Run tests
pytest

# Run with specific host/port
uvicorn app.main:app --reload --host 0.0.0.0 --port 8001

# Check database
psql -d intellidoc
```

### Frontend
```bash
# Install packages
cd frontend && npm install

# Start dev server
npm start

# Run tests
npm test

# Build for production
npm run build

# Type check
npx tsc --noEmit
```

### Database
```bash
# Create database
createdb intellidoc

# Drop database
dropdb intellidoc

# Connect to database
psql -d intellidoc

# List tables
psql -d intellidoc -c "\dt"

# Reset database
dropdb intellidoc && createdb intellidoc
cd backend && source venv/bin/activate
python -c "from app.models.database import init_db; init_db()"
```

## 📁 Project Structure

```
intellidoc-rag-system/
├── backend/              # FastAPI backend
│   ├── app/
│   │   ├── auth/        # Authentication
│   │   ├── models/      # Database models
│   │   ├── routes/      # API endpoints
│   │   ├── schemas/     # Pydantic schemas
│   │   └── services/    # Business logic
│   ├── migrations/      # Alembic migrations
│   └── tests/          # Backend tests
├── frontend/            # React frontend
│   └── src/
│       ├── components/  # UI components
│       ├── pages/      # Page components
│       └── services/   # API integration
└── scripts/            # Helper scripts
```

## 🔑 Environment Variables

### Backend (.env)
```env
DATABASE_URL=postgresql://user:pass@localhost:5432/intellidoc
VECTOR_DB_PATH=./data/chroma
JWT_SECRET_KEY=your-secret-key
MOCK_MODE=true
```

### Frontend (.env)
```env
REACT_APP_API_URL=http://localhost:8000
```

## 🧪 Testing

```bash
# Backend tests
cd backend
source venv/bin/activate
pytest                          # Run all tests
pytest tests/test_auth.py       # Run specific test
pytest --cov=app               # With coverage

# Frontend tests
cd frontend
npm test                       # Run all tests
npm test -- --coverage        # With coverage
```

## 📡 API Endpoints

### Authentication
- `POST /auth/register` - Register user
- `POST /auth/login` - Login
- `GET /auth/me` - Current user
- `POST /auth/refresh` - Refresh token

### Documents
- `POST /documents/upload` - Upload file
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

## 🐛 Debugging

### View Backend Logs
```bash
# In backend terminal, logs appear automatically
# Or check with verbose mode
uvicorn app.main:app --reload --log-level debug
```

### View Frontend Errors
- Open browser DevTools (F12)
- Check Console tab
- Check Network tab for API errors

### Database Queries
```bash
# Check user count
psql -d intellidoc -c "SELECT COUNT(*) FROM users;"

# Check documents
psql -d intellidoc -c "SELECT id, filename, status FROM documents;"

# Check chunks
psql -d intellidoc -c "SELECT COUNT(*) FROM chunks;"
```

## 🔄 Reset Everything

```bash
# Reset database
dropdb intellidoc && createdb intellidoc
cd backend && source venv/bin/activate
python -c "from app.models.database import init_db; init_db()"

# Clear vector store
rm -rf backend/data/chroma

# Clear frontend build
cd frontend && rm -rf build node_modules
npm install
```

## 📦 Adding Dependencies

### Backend
```bash
cd backend
source venv/bin/activate
pip install package-name
pip freeze > requirements.txt
```

### Frontend
```bash
cd frontend
npm install package-name
# package.json is automatically updated
```

## 🎨 Supported File Types

- **PDF** (.pdf) - Via PyPDF2
- **Word** (.docx) - Via python-docx
- **Text** (.txt) - Plain text
- **Markdown** (.md) - Markdown files
- **HTML** (.html, .htm) - Via BeautifulSoup

Max file size: 50MB

## 🔐 Security

- JWT tokens expire in 30 minutes (configurable)
- Passwords hashed with bcrypt
- CORS configured for localhost
- SQL injection protected (SQLAlchemy)
- Input validation (Pydantic)

## 📊 Mock Mode

**Default**: `MOCK_MODE=true`
- No API keys required
- Deterministic embeddings
- Rule-based responses
- Perfect for development

**Production**: `MOCK_MODE=false`
- Requires OPENAI_API_KEY or ANTHROPIC_API_KEY
- Real embeddings and responses

## 🚨 Troubleshooting

| Problem | Solution |
|---------|----------|
| Port 8000 in use | `lsof -ti:8000 \| xargs kill -9` |
| Database error | Check DATABASE_URL, verify PostgreSQL running |
| Module not found | `pip install -r requirements.txt` |
| Frontend won't start | `rm -rf node_modules && npm install` |
| CORS error | Check CORS_ORIGINS in backend config |

## 📚 Documentation

- [README.md](./README.md) - Main documentation
- [GETTING_STARTED.md](./GETTING_STARTED.md) - Setup guide
- [IMPLEMENTATION_SUMMARY.md](./IMPLEMENTATION_SUMMARY.md) - Technical details
- [Backend README](./backend/README.md) - Backend docs
- [Frontend README](./frontend/README.md) - Frontend docs

## 🔍 Verification

```bash
# Run verification script
./scripts/verify.sh

# Check backend health
curl http://localhost:8000/health/

# Check frontend
curl http://localhost:3000
```

## 💡 Tips

1. **Keep terminals open** - Don't close backend/frontend terminals
2. **Check logs** - Errors usually appear in terminal output
3. **Use API docs** - http://localhost:8000/docs for testing
4. **Test incrementally** - Upload one document, ask one question
5. **Read error messages** - They usually tell you exactly what's wrong

## 🎯 Next Steps

1. Upload sample documents
2. Try different question types
3. Explore the API documentation
4. Customize the UI
5. Add your own features
6. Deploy to production

---

**Quick Help**: Run `./scripts/verify.sh` to check your setup!

