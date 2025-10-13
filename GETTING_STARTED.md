# Getting Started with IntelliDoc RAG System

## Quick Start Guide

This guide will help you get the IntelliDoc RAG system up and running in 10 minutes.

## Prerequisites Check

Before starting, ensure you have:

- ✅ Python 3.11 or higher: `python3 --version`
- ✅ Node.js 18 or higher: `node --version`
- ✅ PostgreSQL installed and running: `psql --version`
- ✅ Git (for cloning): `git --version`

## Step-by-Step Setup

### 1. Navigate to Project Directory

```bash
cd intellidoc-rag-system
```

### 2. Create PostgreSQL Database

```bash
# Option 1: Using createdb command
createdb intellidoc

# Option 2: Using psql
psql -U postgres -c "CREATE DATABASE intellidoc;"

# Verify database was created
psql -U postgres -l | grep intellidoc
```

### 3. Setup Backend

```bash
cd backend

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate     # On Windows

# Install dependencies (this may take a few minutes)
pip install -r requirements.txt

# Create .env file
cp .env.example .env
```

### 4. Configure Backend Environment

Edit `backend/.env` and update the DATABASE_URL:

```env
DATABASE_URL=postgresql://YOUR_USERNAME:YOUR_PASSWORD@localhost:5432/intellidoc
```

For example:
```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/intellidoc
```

### 5. Initialize Database

```bash
# Make sure you're in the backend directory with venv activated
cd backend  # if not already there
source venv/bin/activate  # if not already activated

# Initialize the database
python -c "from app.models.database import init_db; init_db()"
```

You should see output indicating tables were created successfully.

### 6. Start Backend Server

```bash
# In backend directory with venv activated
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

**Keep this terminal open!** The backend is now running.

### 7. Setup Frontend (New Terminal)

Open a **new terminal window** and run:

```bash
cd intellidoc-rag-system/frontend

# Install dependencies (this may take a few minutes)
npm install

# Create .env file
cp .env.example .env

# Start frontend
npm start
```

The browser should automatically open to http://localhost:3000

**Keep this terminal open too!**

### 8. Test the Application

1. **Register a new account**
   - Go to http://localhost:3000
   - You'll see the login page
   - Click "Don't have an account? Sign up"
   - Enter email and password
   - Click "Sign up"

2. **Upload a document**
   - After login, click "Documents" in the navigation
   - Drag and drop a file (PDF, DOCX, TXT, HTML, or MD)
   - Wait for processing to complete (status: "completed")

3. **Ask questions**
   - Click "Chat" in the navigation
   - Type a question about your document
   - Get AI-powered responses with source citations!

## Verification Checklist

✅ Backend running on http://localhost:8000
✅ Frontend running on http://localhost:3000
✅ Can register/login
✅ Can upload documents
✅ Can query documents in chat
✅ Responses include source citations

## API Documentation

Once the backend is running, you can access:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

These provide interactive API documentation where you can test endpoints directly!

## Troubleshooting

### Database Connection Error

**Problem**: `OperationalError: could not connect to server`

**Solution**:
1. Check if PostgreSQL is running: `pg_isready`
2. Verify DATABASE_URL in `backend/.env`
3. Make sure database exists: `psql -l | grep intellidoc`

### Frontend Can't Connect to Backend

**Problem**: Network errors in browser console

**Solution**:
1. Verify backend is running on port 8000
2. Check `REACT_APP_API_URL` in `frontend/.env`
3. Clear browser cache and reload

### Module Not Found Errors

**Problem**: `ModuleNotFoundError` when starting backend

**Solution**:
1. Make sure virtual environment is activated
2. Reinstall dependencies: `pip install -r requirements.txt`
3. Check you're in the correct directory

### Port Already in Use

**Problem**: `Address already in use` error

**Solution**:
```bash
# Find and kill process on port 8000
lsof -ti:8000 | xargs kill -9

# Or use a different port
uvicorn app.main:app --reload --port 8001
```

## Testing the System

### Run Backend Tests

```bash
cd backend
source venv/bin/activate
pytest
```

### Run Frontend Tests

```bash
cd frontend
npm test
```

## Next Steps

Now that your system is running:

1. **Explore the Dashboard**: View statistics and recent activity
2. **Upload Multiple Documents**: Build your knowledge base
3. **Try Different Questions**: Test the RAG system
4. **Check API Docs**: Learn about all available endpoints
5. **Read the Code**: Understand how it all works

## Mock Mode

By default, the system runs in **mock mode** which means:
- No OpenAI or Anthropic API keys required
- Responses are generated using rule-based logic
- Perfect for testing and development
- Fully functional RAG pipeline

To enable real LLM integration:
1. Edit `backend/.env`
2. Set `MOCK_MODE=false`
3. Add your `OPENAI_API_KEY` or `ANTHROPIC_API_KEY`
4. Restart the backend server

## Useful Commands

### Backend
```bash
# Start backend
cd backend && source venv/bin/activate && uvicorn app.main:app --reload

# Run tests
cd backend && source venv/bin/activate && pytest

# Check database
psql -d intellidoc -c "\dt"
```

### Frontend
```bash
# Start frontend
cd frontend && npm start

# Run tests
cd frontend && npm test

# Build for production
cd frontend && npm run build
```

## Getting Help

If you encounter issues:

1. Check the main [README.md](./README.md)
2. Review [Backend README](./backend/README.md)
3. Review [Frontend README](./frontend/README.md)
4. Check [Implementation Summary](./IMPLEMENTATION_SUMMARY.md)
5. Look at API documentation at http://localhost:8000/docs

## What's Next?

- Add more documents to build your knowledge base
- Experiment with different types of questions
- Explore the source code to understand the RAG pipeline
- Customize the UI and add new features
- Deploy to production when ready

Happy querying! 🚀

