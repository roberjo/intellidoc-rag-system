# IntelliDoc RAG System - Verification Checklist

Use this checklist to verify your IntelliDoc RAG system is properly set up and working.

## ✅ Pre-Installation Checks

- [ ] Python 3.11+ installed (`python3 --version`)
- [ ] Node.js 18+ installed (`node --version`)
- [ ] PostgreSQL installed (`psql --version`)
- [ ] Git installed (`git --version`)

## ✅ Database Setup

- [ ] PostgreSQL service is running
- [ ] Database `intellidoc` created (`createdb intellidoc`)
- [ ] Can connect to database (`psql -d intellidoc`)
- [ ] Database URL configured in `backend/.env`

## ✅ Backend Setup

- [ ] Backend directory exists (`backend/`)
- [ ] Virtual environment created (`backend/venv/`)
- [ ] Virtual environment activated (prompt shows `(venv)`)
- [ ] Dependencies installed (`pip list | grep fastapi`)
- [ ] `.env` file created from `.env.example`
- [ ] DATABASE_URL configured correctly in `.env`
- [ ] Data directory created (`backend/data/chroma/`)
- [ ] Database tables initialized (run init_db.py)

## ✅ Backend Functionality

- [ ] Backend starts without errors
- [ ] Backend running on http://localhost:8000
- [ ] Root endpoint works (`curl http://localhost:8000/`)
- [ ] Health check works (`curl http://localhost:8000/health/`)
- [ ] API docs accessible (http://localhost:8000/docs)
- [ ] Database health check passes (`curl http://localhost:8000/health/db`)
- [ ] Vector store health check passes (`curl http://localhost:8000/health/vector`)

## ✅ Frontend Setup

- [ ] Frontend directory exists (`frontend/`)
- [ ] Node modules installed (`frontend/node_modules/`)
- [ ] `.env` file created from `.env.example`
- [ ] REACT_APP_API_URL configured correctly
- [ ] Build configuration present (`package.json`, `tsconfig.json`)
- [ ] TailwindCSS configured (`tailwind.config.js`)

## ✅ Frontend Functionality

- [ ] Frontend starts without errors
- [ ] Frontend running on http://localhost:3000
- [ ] Can access login page
- [ ] No console errors in browser DevTools
- [ ] Can see UI elements properly styled

## ✅ Authentication Flow

- [ ] Can access registration form
- [ ] Can register new user (try: test@example.com / password123)
- [ ] Receives JWT token after registration
- [ ] Can login with created credentials
- [ ] Can access dashboard after login
- [ ] Can view user info (`/auth/me`)
- [ ] Logout works properly

## ✅ Document Upload

- [ ] Can access Documents page
- [ ] Drag-and-drop area visible
- [ ] Can select file with file picker
- [ ] Can upload PDF file
- [ ] Can upload DOCX file
- [ ] Can upload TXT file
- [ ] Can upload HTML file
- [ ] Can upload MD file
- [ ] Upload shows progress indicator
- [ ] Document appears in list after upload
- [ ] Document status shows "completed"
- [ ] Chunk count is displayed (> 0)

## ✅ Document Management

- [ ] Documents list displays correctly
- [ ] Can view document metadata
- [ ] Can see document status
- [ ] Can see chunk count
- [ ] Can delete document
- [ ] Deleted document removed from list

## ✅ RAG Query System

- [ ] Can access Chat page
- [ ] Chat interface displays correctly
- [ ] Can type in message input
- [ ] Can send message
- [ ] Receives response from system
- [ ] Response appears in chat
- [ ] Source citations displayed
- [ ] Source citations show document ID
- [ ] Source citations show chunk content
- [ ] Similarity scores displayed
- [ ] Confidence score shown
- [ ] Multiple queries work in sequence

## ✅ Dashboard

- [ ] Dashboard displays correctly
- [ ] Total documents count shown
- [ ] Total chunks count shown
- [ ] Completed documents count shown
- [ ] Recent documents list visible
- [ ] Quick action buttons work

## ✅ Navigation

- [ ] Can navigate to Dashboard
- [ ] Can navigate to Documents
- [ ] Can navigate to Chat
- [ ] Navigation highlights active page
- [ ] Logout button visible
- [ ] Logout redirects to login page

## ✅ Error Handling

- [ ] Invalid login shows error message
- [ ] Duplicate email registration shows error
- [ ] Upload without authentication redirected
- [ ] Unsupported file type rejected
- [ ] Network errors handled gracefully
- [ ] Token expiration handled (redirects to login)

## ✅ Performance

- [ ] Backend starts in < 10 seconds
- [ ] Frontend starts in < 30 seconds
- [ ] Login responds in < 2 seconds
- [ ] Document upload processes in reasonable time
- [ ] Query responses appear in < 5 seconds
- [ ] Page navigation is instant

## ✅ API Testing (via Swagger UI)

- [ ] Can access http://localhost:8000/docs
- [ ] Can test POST /auth/register
- [ ] Can test POST /auth/login
- [ ] Can test GET /auth/me (with token)
- [ ] Can test POST /documents/upload
- [ ] Can test GET /documents
- [ ] Can test POST /query
- [ ] All endpoints return expected responses

## ✅ Database Verification

Run in psql (`psql -d intellidoc`):

- [ ] Users table exists (`\dt users`)
- [ ] Documents table exists (`\dt documents`)
- [ ] Chunks table exists (`\dt chunks`)
- [ ] Query_logs table exists (`\dt query_logs`)
- [ ] Test user exists (`SELECT * FROM users;`)
- [ ] Uploaded documents visible (`SELECT * FROM documents;`)
- [ ] Chunks created (`SELECT COUNT(*) FROM chunks;`)

## ✅ Vector Store Verification

- [ ] Chroma directory exists (`backend/data/chroma/`)
- [ ] Chroma contains data files
- [ ] Collections created for user
- [ ] Vectors stored successfully

## ✅ Testing

- [ ] Backend tests pass (`cd backend && pytest`)
- [ ] No test failures
- [ ] All test fixtures work
- [ ] Frontend tests pass (`cd frontend && npm test`)

## ✅ Documentation

- [ ] README.md is readable and clear
- [ ] GETTING_STARTED.md provides clear instructions
- [ ] QUICK_REFERENCE.md has useful commands
- [ ] IMPLEMENTATION_SUMMARY.md explains architecture
- [ ] Backend README explains API
- [ ] Frontend README explains components

## ✅ Scripts

- [ ] `setup.sh` is executable
- [ ] `setup.sh` runs without errors
- [ ] `verify.sh` is executable
- [ ] `verify.sh` checks system properly
- [ ] `init_db.py` is executable
- [ ] `init_db.py` creates tables successfully

## 📊 Verification Summary

Count your checks:
- **Total Items**: 130+
- **Checked**: ___
- **Failed**: ___
- **Percentage**: ____%

## ✅ Ready for Use

If you've checked most items above (80%+), your system is ready!

### Next Steps:
1. Upload more documents to build knowledge base
2. Experiment with different question types
3. Explore the code to understand internals
4. Customize the UI to your preferences
5. Add new features or parsers
6. Consider deploying to production

## 🚨 Common Issues

If checks are failing, see:
- GETTING_STARTED.md - Setup instructions
- QUICK_REFERENCE.md - Troubleshooting section
- Backend logs - For API errors
- Browser console - For frontend errors

## 🎯 Test Scenarios

Try these end-to-end scenarios:

### Scenario 1: Simple Document Query
1. Upload a short text document about a topic
2. Ask a simple question about the content
3. Verify response includes relevant information
4. Check source citations point to correct document

### Scenario 2: Multiple Documents
1. Upload 3 different documents
2. Ask a question that requires info from multiple docs
3. Verify sources from different documents appear
4. Check similarity scores are reasonable (> 0.5)

### Scenario 3: Complex Query
1. Upload a longer technical document (PDF or DOCX)
2. Ask specific questions about different sections
3. Verify chunk retrieval is accurate
4. Check response quality and relevance

## ✨ Success Criteria Met

Your system is fully functional if:
- ✅ All authentication works
- ✅ Documents upload and process
- ✅ Queries return relevant responses
- ✅ Sources are cited correctly
- ✅ UI is responsive and intuitive
- ✅ No critical errors in logs

## 📞 Need Help?

If verification fails:
1. Run `./scripts/verify.sh` for automated checks
2. Check error messages in terminal
3. Review GETTING_STARTED.md
4. Check QUICK_REFERENCE.md troubleshooting
5. Verify all environment variables set correctly

---

**Congratulations on completing the IntelliDoc RAG System setup!** 🎉

