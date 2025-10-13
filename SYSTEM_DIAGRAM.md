# IntelliDoc RAG System - Architecture Diagrams

## High-Level System Architecture

```
╔══════════════════════════════════════════════════════════════════════╗
║                         INTELLIDOC RAG SYSTEM                         ║
╚══════════════════════════════════════════════════════════════════════╝

┌─────────────────────────────────────────────────────────────────────┐
│                        CLIENT LAYER                                  │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐             │
│  │  Dashboard   │  │  Documents   │  │     Chat     │             │
│  │              │  │              │  │              │             │
│  │ • Stats      │  │ • Upload     │  │ • Natural    │             │
│  │ • Activity   │  │ • Manage     │  │   Language   │             │
│  │ • Quick      │  │ • Status     │  │ • Citations  │             │
│  │   Actions    │  │ • Delete     │  │ • History    │             │
│  └──────────────┘  └──────────────┘  └──────────────┘             │
│                                                                      │
│  Built with: React 18 + TypeScript + TailwindCSS                   │
└─────────────────────────────────────────────────────────────────────┘
                                ↓ HTTPS/REST
┌─────────────────────────────────────────────────────────────────────┐
│                         API GATEWAY                                  │
│  ┌────────────────────────────────────────────────────────┐        │
│  │              FastAPI Application Server                 │        │
│  │  • JWT Authentication Middleware                        │        │
│  │  • CORS Configuration                                   │        │
│  │  • Request Validation (Pydantic)                       │        │
│  │  • Error Handling & Logging                            │        │
│  └────────────────────────────────────────────────────────┘        │
│                                                                      │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐             │
│  │    Auth      │  │  Documents   │  │    Query     │             │
│  │   Routes     │  │   Routes     │  │   Routes     │             │
│  │              │  │              │  │              │             │
│  │ /register    │  │ /upload      │  │ /query       │             │
│  │ /login       │  │ /list        │  │ /stream      │             │
│  │ /refresh     │  │ /delete      │  │              │             │
│  └──────────────┘  └──────────────┘  └──────────────┘             │
└─────────────────────────────────────────────────────────────────────┘
                    ↓                  ↓                  ↓
        ┌───────────────────┬─────────────────┬───────────────────┐
        ↓                   ↓                 ↓                   ↓
┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│   Auth       │  │   Document   │  │   Vector     │  │     RAG      │
│   Service    │  │  Processing  │  │   Store      │  │   Engine     │
│              │  │   Service    │  │   Service    │  │              │
│ • JWT        │  │              │  │              │  │ • Retrieval  │
│ • Password   │  │ • PDF        │  │ • Chroma DB  │  │ • Context    │
│   Hash       │  │ • DOCX       │  │ • Embeddings │  │   Assembly   │
│ • Token      │  │ • TXT/MD     │  │ • Similarity │  │ • LLM        │
│   Refresh    │  │ • HTML       │  │   Search     │  │   Response   │
│              │  │ • Chunking   │  │ • Top-K      │  │ • Citations  │
└──────────────┘  └──────────────┘  └──────────────┘  └──────────────┘
        ↓                   ↓                 ↓                   ↓
┌─────────────────────────────────────────────────────────────────────┐
│                        DATA LAYER                                    │
│  ┌──────────────────────┐         ┌──────────────────────┐         │
│  │   PostgreSQL DB      │         │   Vector Database    │         │
│  │                      │         │      (Chroma)        │         │
│  │  ┌────────────────┐  │         │  ┌────────────────┐  │         │
│  │  │     Users      │  │         │  │   Collection   │  │         │
│  │  │ • id           │  │         │  │    per User    │  │         │
│  │  │ • email        │  │         │  │                │  │         │
│  │  │ • password     │  │         │  │ • Document     │  │         │
│  │  └────────────────┘  │         │  │   Vectors      │  │         │
│  │                      │         │  │ • Embeddings   │  │         │
│  │  ┌────────────────┐  │         │  │ • Metadata     │  │         │
│  │  │   Documents    │  │         │  │ • Similarity   │  │         │
│  │  │ • id           │  │         │  │   Index        │  │         │
│  │  │ • filename     │  │         │  └────────────────┘  │         │
│  │  │ • status       │  │         │                      │         │
│  │  │ • metadata     │  │         │  Persistent Storage  │         │
│  │  └────────────────┘  │         │  ./data/chroma       │         │
│  │                      │         └──────────────────────┘         │
│  │  ┌────────────────┐  │                                          │
│  │  │     Chunks     │  │                                          │
│  │  │ • id           │  │                                          │
│  │  │ • content      │  │                                          │
│  │  │ • vector_id    │  │                                          │
│  │  └────────────────┘  │                                          │
│  │                      │                                          │
│  │  ┌────────────────┐  │                                          │
│  │  │  Query Logs    │  │                                          │
│  │  │ • query        │  │                                          │
│  │  │ • response     │  │                                          │
│  │  │ • sources      │  │                                          │
│  │  └────────────────┘  │                                          │
│  └──────────────────────┘                                          │
└─────────────────────────────────────────────────────────────────────┘
```

## Document Processing Pipeline

```
╔══════════════════════════════════════════════════════════════════════╗
║                    DOCUMENT PROCESSING FLOW                           ║
╚══════════════════════════════════════════════════════════════════════╝

┌─────────────┐
│  User       │
│  Uploads    │
│  Document   │
└──────┬──────┘
       │ POST /documents/upload
       ↓
┌──────────────────────────────────────────────────────────────────────┐
│ 1. VALIDATION                                                         │
│    • Check file size (< 50MB)                                        │
│    • Verify file type (.pdf, .docx, .txt, .html, .md)              │
│    • Authenticate user                                               │
└──────┬───────────────────────────────────────────────────────────────┘
       ↓
┌──────────────────────────────────────────────────────────────────────┐
│ 2. DOCUMENT PARSING                                                   │
│                                                                       │
│    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐          │
│    │ PDF Parser  │    │ DOCX Parser │    │ Text Parser │          │
│    │             │    │             │    │             │          │
│    │ • PyPDF2    │    │ python-docx │    │ • Markdown  │          │
│    │ • Metadata  │    │ • Tables    │    │ • Plain     │          │
│    └─────────────┘    └─────────────┘    └─────────────┘          │
│                                                                       │
│    ┌─────────────┐    ┌─────────────────────────────────┐          │
│    │ HTML Parser │    │     Parser Factory              │          │
│    │             │    │     (Selects appropriate        │          │
│    │ BeautifulSoup│    │      parser by extension)      │          │
│    └─────────────┘    └─────────────────────────────────┘          │
│                                                                       │
│    Output: Extracted text + metadata                                 │
└──────┬───────────────────────────────────────────────────────────────┘
       ↓
┌──────────────────────────────────────────────────────────────────────┐
│ 3. TEXT CHUNKING                                                      │
│                                                                       │
│    Strategy: Paragraph-aware with overlap                            │
│    • Chunk size: 500 words                                           │
│    • Overlap: 50 words                                               │
│    • Preserve structure (paragraphs, sections)                       │
│    • Maintain metadata (page, section, etc.)                         │
│                                                                       │
│    Input:  "Long document text..."                                   │
│    Output: [chunk1, chunk2, chunk3, ...]                            │
└──────┬───────────────────────────────────────────────────────────────┘
       ↓
┌──────────────────────────────────────────────────────────────────────┐
│ 4. EMBEDDING GENERATION                                               │
│                                                                       │
│    ┌─────────────────────────────────────────────────────┐          │
│    │           Mock Mode (Default)                        │          │
│    │  • Deterministic hash-based vectors                 │          │
│    │  • 768-dimensional embeddings                       │          │
│    │  • No API calls required                            │          │
│    │  • Perfect for testing                              │          │
│    └─────────────────────────────────────────────────────┘          │
│                          OR                                           │
│    ┌─────────────────────────────────────────────────────┐          │
│    │         Production Mode (Optional)                   │          │
│    │  • OpenAI text-embedding-ada-002                    │          │
│    │  • Anthropic Claude embeddings                      │          │
│    │  • Custom models supported                          │          │
│    └─────────────────────────────────────────────────────┘          │
│                                                                       │
│    Output: [vector1, vector2, vector3, ...]                         │
└──────┬───────────────────────────────────────────────────────────────┘
       ↓
┌──────────────────────────────────────────────────────────────────────┐
│ 5. STORAGE                                                            │
│                                                                       │
│    ┌────────────────────────┐      ┌────────────────────────┐       │
│    │   PostgreSQL           │      │   Chroma Vector DB     │       │
│    │                        │      │                        │       │
│    │  • Document metadata   │      │  • Chunk vectors       │       │
│    │  • User relationships  │      │  • Metadata            │       │
│    │  • Status tracking     │      │  • Similarity index    │       │
│    │  • Chunk references    │      │  • Fast search         │       │
│    └────────────────────────┘      └────────────────────────┘       │
└──────┬───────────────────────────────────────────────────────────────┘
       ↓
┌──────────────────────────────────────────────────────────────────────┐
│ 6. COMPLETION                                                         │
│    • Update document status: "completed"                             │
│    • Record chunk count                                              │
│    • Return success response to user                                 │
└──────────────────────────────────────────────────────────────────────┘
```

## RAG Query Pipeline

```
╔══════════════════════════════════════════════════════════════════════╗
║                         RAG QUERY FLOW                                ║
╚══════════════════════════════════════════════════════════════════════╝

┌─────────────┐
│  User       │
│  Asks       │
│  Question   │
└──────┬──────┘
       │ POST /query
       │ {"query": "What is...?"}
       ↓
┌──────────────────────────────────────────────────────────────────────┐
│ 1. QUERY EMBEDDING                                                    │
│    • Convert question to vector                                      │
│    • Use same embedding model as documents                           │
│    • 768-dimensional vector                                          │
│                                                                       │
│    Input:  "What is the main topic?"                                │
│    Output: [0.023, -0.145, 0.892, ...]                             │
└──────┬───────────────────────────────────────────────────────────────┘
       ↓
┌──────────────────────────────────────────────────────────────────────┐
│ 2. VECTOR SIMILARITY SEARCH                                           │
│                                                                       │
│    Search Chroma DB:                                                 │
│    • User-specific collection                                        │
│    • Cosine similarity                                               │
│    • Top-K retrieval (default: 5)                                    │
│    • Minimum threshold (default: 0.7)                                │
│                                                                       │
│    Query Vector ──→ [Compare] ──→ Most Similar Chunks               │
│                        ↓                                              │
│                   Ranked Results:                                     │
│                   1. Chunk A (similarity: 0.92)                      │
│                   2. Chunk B (similarity: 0.87)                      │
│                   3. Chunk C (similarity: 0.81)                      │
│                   4. Chunk D (similarity: 0.76)                      │
│                   5. Chunk E (similarity: 0.72)                      │
└──────┬───────────────────────────────────────────────────────────────┘
       ↓
┌──────────────────────────────────────────────────────────────────────┐
│ 3. CONTEXT ASSEMBLY                                                   │
│                                                                       │
│    For each retrieved chunk:                                         │
│    • Fetch full content                                              │
│    • Get metadata (document_id, page, section)                       │
│    • Calculate relevance score                                       │
│    • Order by similarity                                             │
│                                                                       │
│    Context = """                                                     │
│    [1] From Document X, Page 5:                                      │
│    "The main topic is..."                                            │
│                                                                       │
│    [2] From Document Y, Section 2:                                   │
│    "Additionally, we found..."                                       │
│    """                                                               │
└──────┬───────────────────────────────────────────────────────────────┘
       ↓
┌──────────────────────────────────────────────────────────────────────┐
│ 4. RESPONSE GENERATION                                                │
│                                                                       │
│    ┌─────────────────────────────────────────────────────┐          │
│    │           Mock LLM (Default)                         │          │
│    │                                                      │          │
│    │  • Extract relevant sentences from context          │          │
│    │  • Match keywords from query                        │          │
│    │  • Build coherent response                          │          │
│    │  • Add source citations                             │          │
│    │                                                      │          │
│    │  Response Template:                                 │          │
│    │  "Based on the documents, [summary]. This          │          │
│    │   information comes from [sources]."               │          │
│    └─────────────────────────────────────────────────────┘          │
│                          OR                                           │
│    ┌─────────────────────────────────────────────────────┐          │
│    │       Production LLM (Optional)                      │          │
│    │                                                      │          │
│    │  Prompt:                                            │          │
│    │  "Answer this question using only the context:     │          │
│    │   Question: {query}                                │          │
│    │   Context: {retrieved_chunks}                      │          │
│    │   Cite your sources."                              │          │
│    │                                                      │          │
│    │  Model: GPT-4, Claude, etc.                        │          │
│    └─────────────────────────────────────────────────────┘          │
└──────┬───────────────────────────────────────────────────────────────┘
       ↓
┌──────────────────────────────────────────────────────────────────────┐
│ 5. RESPONSE FORMATTING                                                │
│                                                                       │
│    {                                                                  │
│      "query": "What is the main topic?",                            │
│      "response": "Based on the documents, the main topic is...",    │
│      "sources": [                                                    │
│        {                                                             │
│          "document_id": 123,                                         │
│          "chunk_index": 5,                                           │
│          "content": "The main topic is...",                          │
│          "similarity": 0.92                                          │
│        },                                                            │
│        ...                                                           │
│      ],                                                              │
│      "metadata": {                                                   │
│        "chunks_retrieved": 5,                                        │
│        "chunks_used": 3,                                             │
│        "confidence": 0.87,                                           │
│        "model": "mock-llm-v1"                                        │
│      }                                                               │
│    }                                                                 │
└──────┬───────────────────────────────────────────────────────────────┘
       ↓
┌──────────────────────────────────────────────────────────────────────┐
│ 6. AUDIT LOGGING                                                      │
│    • Save query and response to query_logs table                     │
│    • Record sources used                                             │
│    • Track response time                                             │
│    • Enable compliance and analytics                                 │
└──────┬───────────────────────────────────────────────────────────────┘
       ↓
┌─────────────┐
│  User       │
│  Receives   │
│  Answer     │
│  + Sources  │
└─────────────┘
```

## Technology Stack Diagram

```
╔══════════════════════════════════════════════════════════════════════╗
║                      TECHNOLOGY STACK                                 ║
╚══════════════════════════════════════════════════════════════════════╝

┌─────────────────────────────────────────────────────────────────────┐
│                       FRONTEND LAYER                                 │
├─────────────────────────────────────────────────────────────────────┤
│  React 18.2                │  Component Framework                    │
│  TypeScript 4.9            │  Type Safety                            │
│  TailwindCSS 3.4           │  Styling & Design                       │
│  React Router 6.21         │  Navigation & Routing                   │
│  React Query 3.39          │  State Management                       │
│  Axios 1.6                 │  HTTP Client                            │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│                       BACKEND LAYER                                  │
├─────────────────────────────────────────────────────────────────────┤
│  FastAPI 0.109             │  Web Framework                          │
│  Uvicorn 0.27              │  ASGI Server                            │
│  Pydantic 2.5              │  Data Validation                        │
│  Python-Jose 3.3           │  JWT Handling                           │
│  Passlib 1.7               │  Password Hashing                       │
│  SQLAlchemy 2.0            │  ORM                                    │
│  Alembic 1.13              │  Migrations                             │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│                    DOCUMENT PROCESSING                               │
├─────────────────────────────────────────────────────────────────────┤
│  PyPDF2 3.0                │  PDF Parser                             │
│  python-docx 1.1           │  DOCX Parser                            │
│  BeautifulSoup4 4.12       │  HTML Parser                            │
│  Markdown 3.5              │  Markdown Parser                        │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│                    VECTOR & AI LAYER                                 │
├─────────────────────────────────────────────────────────────────────┤
│  ChromaDB 0.4.22           │  Vector Database                        │
│  NumPy 1.24+               │  Numerical Operations                   │
│  Mock Embeddings           │  Deterministic Vectors                  │
│  [Optional] OpenAI         │  Production Embeddings                  │
│  [Optional] Anthropic      │  Production LLM                         │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│                       DATABASE LAYER                                 │
├─────────────────────────────────────────────────────────────────────┤
│  PostgreSQL 12+            │  Relational Database                    │
│  Psycopg2 2.9              │  PostgreSQL Adapter                     │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│                      TESTING & QUALITY                               │
├─────────────────────────────────────────────────────────────────────┤
│  Pytest 7.4                │  Backend Testing                        │
│  Pytest-asyncio 0.23       │  Async Test Support                     │
│  React Testing Library     │  Frontend Testing                       │
│  Coverage.py               │  Code Coverage                          │
└─────────────────────────────────────────────────────────────────────┘
```

## Data Flow Architecture

```
╔══════════════════════════════════════════════════════════════════════╗
║                         DATA FLOW                                     ║
╚══════════════════════════════════════════════════════════════════════╝

User Authentication Flow:
┌──────┐    POST /auth/register    ┌──────────┐
│      │ ──────────────────────→   │          │
│      │    {email, password}      │  FastAPI │
│      │                            │          │
│ User │ ←──────────────────────   │  Server  │
│      │    {access_token}         │          │
│      │                            └──────────┘
│      │                                 ↓
└──────┘                            ┌──────────┐
                                    │PostgreSQL│
                                    │          │
                                    │  users   │
                                    └──────────┘

Document Upload Flow:
┌──────┐    POST /documents/upload  ┌──────────┐
│      │ ──────────────────────→   │  Parse   │
│      │    {file: document.pdf}   │  Extract │
│ User │                            │  Text    │
│      │                            └─────┬────┘
│      │                                  ↓
│      │                            ┌─────────┐
│      │                            │ Chunk   │
│      │                            │ Text    │
│      │                            └────┬────┘
│      │                                 ↓
│      │                            ┌────────┐
│      │                            │Generate│
│      │                            │Vectors │
│      │                            └───┬────┘
│      │                                ↓
│      │                      ┌─────────┴─────────┐
│      │                      ↓                   ↓
│      │                 ┌──────────┐      ┌──────────┐
│      │ ←───────────    │PostgreSQL│      │  Chroma  │
│      │  {success}      │documents │      │  vectors │
└──────┘                 │chunks    │      │          │
                         └──────────┘      └──────────┘

Query Flow:
┌──────┐    POST /query             ┌──────────┐
│      │ ──────────────────────→   │  Embed   │
│      │    {query: "What is?"}    │  Query   │
│ User │                            └─────┬────┘
│      │                                  ↓
│      │                            ┌──────────┐
│      │                            │  Search  │
│      │                            │  Chroma  │
│      │                            └─────┬────┘
│      │                                  ↓
│      │                            ┌──────────┐
│      │                            │ Retrieve │
│      │                            │  Top-K   │
│      │                            └─────┬────┘
│      │                                  ↓
│      │                            ┌──────────┐
│      │                            │ Generate │
│      │                            │ Response │
│      │                            └─────┬────┘
│      │                                  ↓
│      │ ←──────────────────────   ┌──────────┐
│      │  {response + sources}     │  Save    │
└──────┘                            │  Log     │
                                    └──────────┘
```

## Security Architecture

```
╔══════════════════════════════════════════════════════════════════════╗
║                      SECURITY LAYERS                                  ║
╚══════════════════════════════════════════════════════════════════════╝

┌─────────────────────────────────────────────────────────────────────┐
│ 1. AUTHENTICATION & AUTHORIZATION                                    │
├─────────────────────────────────────────────────────────────────────┤
│  ✓ JWT Token-based authentication                                   │
│  ✓ Bcrypt password hashing (cost factor: 12)                        │
│  ✓ Token expiration (30 minutes)                                    │
│  ✓ Refresh token support                                            │
│  ✓ User session management                                          │
│  ✓ Role-based access control ready                                  │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│ 2. DATA PROTECTION                                                   │
├─────────────────────────────────────────────────────────────────────┤
│  ✓ User data isolation (per-user collections)                       │
│  ✓ SQL injection protection (SQLAlchemy ORM)                        │
│  ✓ XSS protection (React escaping)                                  │
│  ✓ CSRF protection ready                                            │
│  ✓ Input validation (Pydantic schemas)                              │
│  ✓ File type validation                                             │
│  ✓ File size limits (50MB)                                          │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│ 3. NETWORK SECURITY                                                  │
├─────────────────────────────────────────────────────────────────────┤
│  ✓ CORS configuration                                               │
│  ✓ HTTPS ready                                                      │
│  ✓ Rate limiting ready                                              │
│  ✓ Request size limits                                              │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│ 4. AUDIT & COMPLIANCE                                                │
├─────────────────────────────────────────────────────────────────────┤
│  ✓ Query logging (all interactions tracked)                         │
│  ✓ User action audit trail                                          │
│  ✓ Timestamps on all records                                        │
│  ✓ Source tracking for responses                                    │
│  ✓ GDPR-ready data deletion                                         │
└─────────────────────────────────────────────────────────────────────┘
```

---

## Mermaid Diagrams (For Presentations)

### System Overview
```mermaid
graph TB
    User[User Interface]
    API[FastAPI Backend]
    Auth[Auth Service]
    DocProc[Document Processing]
    Vector[Vector Store]
    RAG[RAG Engine]
    PG[(PostgreSQL)]
    Chroma[(Chroma DB)]
    
    User -->|HTTPS| API
    API --> Auth
    API --> DocProc
    API --> RAG
    
    Auth --> PG
    DocProc --> PG
    DocProc --> Chroma
    RAG --> Chroma
    RAG --> PG
```

### RAG Query Flow
```mermaid
sequenceDiagram
    participant U as User
    participant API as FastAPI
    participant VS as Vector Store
    participant LLM as LLM Service
    participant DB as Database
    
    U->>API: POST /query {"query": "..."}
    API->>VS: Embed query
    VS-->>API: Query vector
    API->>VS: Search similar chunks
    VS-->>API: Top-K results
    API->>LLM: Generate response
    LLM-->>API: Response + citations
    API->>DB: Log query
    API-->>U: Response with sources
```

---

*These diagrams provide a comprehensive view of the IntelliDoc RAG System architecture, data flow, and security measures.*

