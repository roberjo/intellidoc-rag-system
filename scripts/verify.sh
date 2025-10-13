#!/bin/bash

# IntelliDoc RAG System - Verification Script
# Checks if everything is properly configured

set -e

echo "🔍 IntelliDoc RAG System - Verification"
echo "========================================"
echo ""

# Color codes
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check function
check() {
    if [ $? -eq 0 ]; then
        echo -e "${GREEN}✓${NC} $1"
        return 0
    else
        echo -e "${RED}✗${NC} $1"
        return 1
    fi
}

echo "Checking prerequisites..."
echo ""

# Check Python
python3 --version > /dev/null 2>&1
check "Python 3 installed"

# Check Node
node --version > /dev/null 2>&1
check "Node.js installed"

# Check PostgreSQL
psql --version > /dev/null 2>&1
check "PostgreSQL installed"

echo ""
echo "Checking project structure..."
echo ""

# Check backend structure
[ -d "backend/app" ] && check "Backend app directory exists" || check "Backend app directory exists"
[ -f "backend/requirements.txt" ] && check "Backend requirements.txt exists" || check "Backend requirements.txt exists"
[ -f "backend/app/main.py" ] && check "Backend main.py exists" || check "Backend main.py exists"

# Check frontend structure
[ -d "frontend/src" ] && check "Frontend src directory exists" || check "Frontend src directory exists"
[ -f "frontend/package.json" ] && check "Frontend package.json exists" || check "Frontend package.json exists"
[ -f "frontend/src/App.tsx" ] && check "Frontend App.tsx exists" || check "Frontend App.tsx exists"

echo ""
echo "Checking environment files..."
echo ""

# Check .env files
if [ -f "backend/.env" ]; then
    check "Backend .env exists"
else
    echo -e "${YELLOW}⚠${NC} Backend .env not found (run: cp backend/.env.example backend/.env)"
fi

if [ -f "frontend/.env" ]; then
    check "Frontend .env exists"
else
    echo -e "${YELLOW}⚠${NC} Frontend .env not found (run: cp frontend/.env.example frontend/.env)"
fi

echo ""
echo "Checking virtual environment..."
echo ""

if [ -d "backend/venv" ]; then
    check "Backend virtual environment exists"
    
    # Check if packages are installed
    if [ -f "backend/venv/bin/python" ] || [ -f "backend/venv/Scripts/python.exe" ]; then
        check "Virtual environment has Python"
    fi
else
    echo -e "${YELLOW}⚠${NC} Backend virtual environment not found (run: cd backend && python3 -m venv venv)"
fi

echo ""
echo "Checking Node modules..."
echo ""

if [ -d "frontend/node_modules" ]; then
    check "Frontend node_modules exists"
else
    echo -e "${YELLOW}⚠${NC} Frontend node_modules not found (run: cd frontend && npm install)"
fi

echo ""
echo "Checking database..."
echo ""

if command -v psql > /dev/null 2>&1; then
    if psql -lqt 2>/dev/null | cut -d \| -f 1 | grep -qw intellidoc; then
        check "Database 'intellidoc' exists"
    else
        echo -e "${YELLOW}⚠${NC} Database 'intellidoc' not found (run: createdb intellidoc)"
    fi
else
    echo -e "${YELLOW}⚠${NC} Cannot check database (psql not in PATH)"
fi

echo ""
echo "Checking services..."
echo ""

# Check if backend is running
if curl -s http://localhost:8000/health/ > /dev/null 2>&1; then
    check "Backend is running on port 8000"
else
    echo -e "${YELLOW}⚠${NC} Backend not running (start with: cd backend && uvicorn app.main:app --reload)"
fi

# Check if frontend is running
if curl -s http://localhost:3000 > /dev/null 2>&1; then
    check "Frontend is running on port 3000"
else
    echo -e "${YELLOW}⚠${NC} Frontend not running (start with: cd frontend && npm start)"
fi

echo ""
echo "================================"
echo "Verification complete!"
echo ""
echo "Next steps:"
echo "1. If any checks failed, follow the suggestions above"
echo "2. See GETTING_STARTED.md for detailed setup instructions"
echo "3. See README.md for full documentation"
echo ""

