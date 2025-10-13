# IntelliDoc Frontend

React TypeScript frontend for the IntelliDoc RAG system.

## Features

- 🎨 Modern UI with TailwindCSS
- 🔐 JWT-based authentication
- 📤 Drag-and-drop document upload
- 💬 Real-time chat interface
- 📊 Document management dashboard
- 🔍 Source citations for responses
- ⚡ Fast and responsive

## Setup

### Prerequisites

- Node.js 18+
- npm or yarn

### Installation

1. Install dependencies:
```bash
npm install
```

2. Configure environment:
```bash
cp .env.example .env
# Edit .env with your API URL
```

3. Start development server:
```bash
npm start
```

The app will open at [http://localhost:3000](http://localhost:3000).

## Available Scripts

### `npm start`

Runs the app in development mode at http://localhost:3000.

### `npm test`

Launches the test runner in interactive watch mode.

### `npm run build`

Builds the app for production to the `build` folder.

## Project Structure

```
frontend/
├── public/              # Static files
├── src/
│   ├── components/      # Reusable UI components
│   │   ├── AuthForm.tsx
│   │   ├── ChatInterface.tsx
│   │   ├── DocumentUpload.tsx
│   │   ├── DocumentList.tsx
│   │   ├── SourceCitation.tsx
│   │   └── Layout.tsx
│   ├── pages/           # Page components
│   │   ├── Login.tsx
│   │   ├── Dashboard.tsx
│   │   ├── Documents.tsx
│   │   └── Chat.tsx
│   ├── services/        # API services
│   │   ├── api.ts
│   │   ├── auth.service.ts
│   │   ├── document.service.ts
│   │   └── query.service.ts
│   ├── App.tsx          # Main app component
│   ├── index.tsx        # Entry point
│   └── index.css        # Global styles
└── package.json
```

## Configuration

### Environment Variables

Create a `.env` file with:

```env
REACT_APP_API_URL=http://localhost:8000
```

## Features

### Authentication
- User registration and login
- JWT token management
- Protected routes
- Auto-redirect on token expiration

### Document Management
- Upload documents (PDF, DOCX, TXT, HTML, MD)
- View document list with status
- Delete documents
- Track processing status
- View chunk counts

### Chat Interface
- Natural language queries
- Real-time responses
- Source citations
- Confidence scores
- Message history

### Dashboard
- Quick stats overview
- Recent documents
- Quick action buttons

## UI Components

### AuthForm
Login and registration form with email/password authentication.

### ChatInterface
Main chat component with message history and source citations.

### DocumentUpload
Drag-and-drop file upload with progress indicator.

### DocumentList
Table view of all documents with status indicators.

### SourceCitation
Display source documents for AI responses with similarity scores.

### Layout
Main application layout with navigation and header.

## Styling

The app uses TailwindCSS for styling with a custom color palette:

- Primary: Blue shades (#3b82f6)
- Success: Green
- Warning: Yellow
- Error: Red

## API Integration

All API calls are handled through service files:

- `api.ts` - Axios instance with auth interceptors
- `auth.service.ts` - Authentication endpoints
- `document.service.ts` - Document management
- `query.service.ts` - RAG queries

## State Management

- React Query for server state
- Local state with useState hooks
- LocalStorage for auth tokens

## Testing

Run tests with:

```bash
npm test
```

## Building for Production

Build optimized production bundle:

```bash
npm run build
```

The build will be in the `build/` directory, ready to be deployed.

