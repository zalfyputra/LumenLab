# LumenLab: Personal AI Research Hub

<div align="center">

**Your central place to store papers, notes, and experiments, with an LLM sitting on top to summarize, organize, and answer questions about your reading.**

[Features](#features) • [Tech Stack](#tech-stack) • [Getting Started](#getting-started) • [Documentation](#documentation)

</div>

---

## Overview

LumenLab is a personal AI research hub that helps researchers manage their papers, notes, and experiments. It uses AI (Gemini and local Ollama models) to automatically summarize papers, generate insights, enable semantic search, and answer questions about your research library.

### Key Features

- 📚 **Papers Library**: Import and manage research papers (PDF, arXiv, etc.)
- 📝 **Smart Notes**: Create notes with AI-powered structuring and cleanup
- 🧪 **Experiment Tracking**: Track LangGraph/agent experiments with metrics
- 🤖 **Multi-Model Support**: Use Gemini (cloud) and Ollama (local) models
- 🔍 **Semantic Search**: Vector-based search across your entire library
- 💬 **Q&A System**: Ask questions and get answers from your research
- 📊 **Dashboard**: Beautiful UI built with shadcn/ui components

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     Frontend (Next.js)                      │
│  - shadcn/ui components (dashboard-01 block)                │
│  - Papers, Notes, Experiments, Models pages                 │
│  - Semantic search interface                                │
└─────────────────────────────────────────────────────────────┘
                              │
                              │ HTTP/REST
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    Backend (FastAPI)                        │
│  - REST API endpoints                                       │
│  - AI service integration (Gemini/Ollama)                   │
│  - LangChain/LangGraph orchestration                        │
└─────────────────────────────────────────────────────────────┘
                              │
                ┌─────────────┴─────────────┐
                ▼                           ▼
┌──────────────────────────┐  ┌──────────────────────────┐
│ PostgreSQL + pgvector    │  │  AI Models               │
│ - Papers, Notes, etc.    │  │  - Google Gemini (cloud) │
│ - Vector embeddings      │  │  - Ollama (local)        │
└──────────────────────────┘  └──────────────────────────┘
```

## Tech Stack

### Frontend
- **Framework**: Next.js 15 with App Router
- **UI Library**: [shadcn/ui](https://ui.shadcn.com/blocks) (dashboard-01 block)
- **Styling**: Tailwind CSS
- **Icons**: Tabler Icons
- **Charts**: Recharts (via shadcn/ui chart components)
- **Tables**: TanStack Table

### Backend
- **Framework**: FastAPI (Python)
- **Database**: PostgreSQL with pgvector extension
- **ORM**: SQLAlchemy
- **AI/LLM**: 
  - Google Gemini (via `google-generativeai`)
  - Ollama (local models)
  - LangChain & LangGraph for orchestration
- **Vector Search**: pgvector for semantic similarity

## Getting Started

### Prerequisites

- Node.js 18+ and npm/yarn
- Python 3.10+
- PostgreSQL 14+ with pgvector extension
- Google AI API key (for Gemini)
- Ollama (optional, for local models)

### 1. Clone the Repository

```bash
git clone <repository-url>
cd lumenlab
```

### 2. Set Up the Backend

```bash
cd backend

# Install dependencies
pip install -r requirements.txt

# Set up PostgreSQL with pgvector
createdb lumenlab
psql lumenlab -c "CREATE EXTENSION vector;"

# Create .env file
cat > .env << EOF
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/lumenlab
GOOGLE_API_KEY=your_gemini_api_key_here
OLLAMA_BASE_URL=http://localhost:11434
API_HOST=0.0.0.0
API_PORT=8000
DEBUG=True
EOF

# Run the server
python -m app.main
```

The API will be available at `http://localhost:8000`

### 3. Set Up the Frontend

```bash
cd frontend

# Install dependencies
npm install

# Create .env.local file
cat > .env.local << EOF
NEXT_PUBLIC_API_URL=http://localhost:8000
EOF

# Run the development server
npm run dev
```

The frontend will be available at `http://localhost:3000`

### 4. (Optional) Set Up Ollama

For local model support:

```bash
# Install Ollama (macOS/Linux)
curl -fsSL https://ollama.com/install.sh | sh

# Pull models
ollama pull llama3.1
ollama pull nomic-embed-text
```

## Project Structure

```
lumenlab/
├── frontend/                 # Next.js frontend
│   ├── app/
│   │   ├── dashboard/       # Main dashboard page
│   │   ├── papers/          # Papers management
│   │   ├── notes/           # Notes management
│   │   ├── experiments/     # Experiment tracking
│   │   └── models/          # Model configuration
│   ├── components/
│   │   ├── ui/              # shadcn/ui components
│   │   ├── app-sidebar.tsx  # Navigation sidebar
│   │   ├── section-cards.tsx # Dashboard cards
│   │   └── ...
│   └── package.json
│
├── backend/                  # FastAPI backend
│   ├── app/
│   │   ├── routers/         # API endpoints
│   │   │   ├── papers.py
│   │   │   ├── notes.py
│   │   │   ├── experiments.py
│   │   │   ├── models.py
│   │   │   └── search.py
│   │   ├── services/        # AI services
│   │   │   └── ai_service.py
│   │   ├── models.py        # Database models
│   │   ├── schemas.py       # Pydantic schemas
│   │   ├── database.py      # Database setup
│   │   ├── config.py        # Configuration
│   │   └── main.py          # FastAPI app
│   └── requirements.txt
│
└── README.md
```

## Features in Detail

### 1. Papers Management

- **Import papers** from PDF, arXiv, or URLs
- **AI-generated summaries** using Gemini or Ollama
- **Automatic tagging** by topic (LLMs, RAG, Vision, etc.)
- **Key points extraction** for quick reference
- **Status tracking**: unread, skimming, deep read, revisited
- **Related papers** suggestions

### 2. Notes System

- **Create notes** linked to papers or standalone
- **AI cleanup**: Let Gemini/Ollama structure your notes
- **Automatic tagging** and categorization
- **Rich text support** for detailed note-taking
- **Search across notes** with semantic search

### 3. Experiment Tracking

- **Track experiments** with LangGraph/agents
- **Store configurations**: prompts, parameters, datasets
- **Record metrics**: accuracy, latency, success rates
- **Compare runs** across different models
- **Visualize performance** with charts
- **AI insights**: Why some configs performed better

### 4. Model Management

- **Configure models**: Gemini, Ollama, custom
- **Track usage**: which models for which tasks
- **Performance metrics**: speed, quality, cost
- **Multi-model strategy**: cloud + local hybrid
- **Easy switching** between models

### 5. Semantic Search & Q&A

- **Vector embeddings** using Gemini or local models
- **Semantic search** across papers, paragraphs, and notes
- **Question answering** with source citations
- **Context-aware responses** from your research
- **Find related content** automatically

## API Documentation

Once the backend is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Key Endpoints

```
Papers:
  GET    /papers/              List all papers
  POST   /papers/              Create paper
  POST   /papers/{id}/summarize  Generate AI summary

Notes:
  GET    /notes/               List all notes
  POST   /notes/               Create note

Experiments:
  GET    /experiments/         List experiments
  POST   /experiments/         Create experiment

Models:
  GET    /models/              List models
  POST   /models/              Add model

Search:
  POST   /search/semantic      Semantic search
  POST   /search/qa            Question answering
```

## Usage Examples

### Import and Summarize a Paper

```bash
# 1. Create a paper
curl -X POST "http://localhost:8000/papers/" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Attention Is All You Need",
    "authors": "Vaswani et al.",
    "year": 2017,
    "abstract": "The dominant sequence transduction models..."
  }'

# 2. Generate AI summary
curl -X POST "http://localhost:8000/papers/1/summarize?model=gemini"
```

### Ask a Question

```bash
curl -X POST "http://localhost:8000/search/qa" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "What are the main approaches to RAG evaluation?",
    "model": "gemini"
  }'
```

### Semantic Search

```bash
curl -X POST "http://localhost:8000/search/semantic" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "tool use in LLMs after 2023",
    "limit": 10
  }'
```

## Configuration

### Backend (.env)

```bash
DATABASE_URL=postgresql://user:password@localhost:5432/lumenlab
GOOGLE_API_KEY=your_gemini_api_key
OLLAMA_BASE_URL=http://localhost:11434
API_HOST=0.0.0.0
API_PORT=8000
DEBUG=True
```

### Frontend (.env.local)

```bash
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## Roadmap

- [ ] PDF text extraction and parsing
- [ ] arXiv integration for automatic imports
- [ ] LangGraph workflow builder UI
- [ ] Collaborative features (share papers/notes)
- [ ] Mobile app
- [ ] Browser extension for quick imports
- [ ] Advanced analytics and insights
- [ ] Export to Markdown/LaTeX

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License - see LICENSE file for details

## Acknowledgments

- [shadcn/ui](https://ui.shadcn.com/) for the beautiful UI components
- [FastAPI](https://fastapi.tiangolo.com/) for the excellent Python framework
- [LangChain](https://www.langchain.com/) for LLM orchestration tools
- [pgvector](https://github.com/pgvector/pgvector) for vector similarity search

---

Built with ❤️ for researchers who want to supercharge their reading workflow with AI.

