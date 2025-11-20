# LumenLab Architecture

## System Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                         User Browser                            │
│                     http://localhost:3000                       │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             │ HTTP Requests
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Frontend (Next.js 15)                        │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  Pages (App Router)                                      │  │
│  │  • /dashboard    - Main dashboard with metrics          │  │
│  │  • /papers       - Papers management                    │  │
│  │  • /notes        - Notes system                         │  │
│  │  • /experiments  - Experiment tracking                  │  │
│  │  • /models       - Model configuration                  │  │
│  └──────────────────────────────────────────────────────────┘  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  Components (shadcn/ui)                                  │  │
│  │  • AppSidebar    - Navigation                           │  │
│  │  • SectionCards  - Metric cards                         │  │
│  │  • DataTable     - Data tables                          │  │
│  │  • Charts        - Interactive visualizations           │  │
│  └──────────────────────────────────────────────────────────┘  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  API Client (lib/api.ts)                                 │  │
│  │  • Type-safe API calls                                   │  │
│  │  • Request/response handling                             │  │
│  └──────────────────────────────────────────────────────────┘  │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             │ REST API (JSON)
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Backend (FastAPI)                            │
│                  http://localhost:8000                          │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  API Routers                                             │  │
│  │  • /papers       - Papers CRUD + summarization          │  │
│  │  • /notes        - Notes CRUD                           │  │
│  │  • /experiments  - Experiments CRUD                     │  │
│  │  • /models       - Models CRUD                          │  │
│  │  • /search       - Semantic search + Q&A                │  │
│  └──────────────────────────────────────────────────────────┘  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  Services                                                │  │
│  │  • AIService     - Gemini & Ollama integration          │  │
│  │    - Summarization                                       │  │
│  │    - Embeddings generation                               │  │
│  │    - Question answering                                  │  │
│  └──────────────────────────────────────────────────────────┘  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  Database Layer (SQLAlchemy)                             │  │
│  │  • Models        - ORM models                            │  │
│  │  • Schemas       - Pydantic validation                   │  │
│  │  • Database      - Connection management                 │  │
│  └──────────────────────────────────────────────────────────┘  │
└────────────────┬───────────────────────────┬────────────────────┘
                 │                           │
                 │ SQL Queries               │ API Calls
                 ▼                           ▼
┌────────────────────────────┐  ┌──────────────────────────────┐
│  PostgreSQL + pgvector     │  │    AI Models                 │
│  • papers                  │  │  ┌────────────────────────┐  │
│  • notes                   │  │  │  Google Gemini         │  │
│  • experiments             │  │  │  • 1.5 Pro             │  │
│  • models                  │  │  │  • 1.5 Flash           │  │
│  • embeddings (vectors)    │  │  │  • text-embedding-004  │  │
│                            │  │  └────────────────────────┘  │
│  Vector Similarity Search  │  │  ┌────────────────────────┐  │
│  with pgvector extension   │  │  │  Ollama (Local)        │  │
│                            │  │  │  • Llama 3.1 70B       │  │
│                            │  │  │  • nomic-embed-text    │  │
│                            │  │  └────────────────────────┘  │
└────────────────────────────┘  └──────────────────────────────┘
```

## Data Flow

### 1. Paper Import & Summarization

```
User (Frontend)
    │
    │ POST /papers/ {title, authors, abstract, ...}
    ▼
FastAPI Router (papers.py)
    │
    │ Create Paper object
    ▼
SQLAlchemy ORM
    │
    │ INSERT INTO papers
    ▼
PostgreSQL
    │
    │ Return paper with ID
    ▼
User clicks "Summarize"
    │
    │ POST /papers/{id}/summarize?model=gemini
    ▼
FastAPI Router
    │
    │ Fetch paper text
    ▼
AIService.generate_summary_gemini()
    │
    │ API call with paper text
    ▼
Google Gemini API
    │
    │ Return {summary, key_points, tags}
    ▼
FastAPI Router
    │
    │ UPDATE paper SET ai_summary=..., ai_key_points=..., ai_tags=...
    ▼
PostgreSQL
    │
    │ Return updated paper
    ▼
Frontend displays summary
```

### 2. Semantic Search

```
User enters search query
    │
    │ POST /search/semantic {query: "transformer architecture"}
    ▼
FastAPI Router (search.py)
    │
    │ Generate query embedding
    ▼
AIService.generate_embeddings_gemini()
    │
    │ API call
    ▼
Google Gemini (text-embedding-004)
    │
    │ Return 768-dim vector
    ▼
FastAPI Router
    │
    │ SELECT * FROM embeddings ORDER BY vector <=> query_vector LIMIT 10
    ▼
PostgreSQL + pgvector
    │
    │ Vector similarity search
    │ Return top 10 most similar chunks
    ▼
FastAPI Router
    │
    │ Enrich with titles from papers/notes tables
    ▼
Frontend displays results
```

### 3. Question Answering

```
User asks question
    │
    │ POST /search/qa {question: "What is RAG?"}
    ▼
FastAPI Router (search.py)
    │
    │ 1. Perform semantic search for relevant context
    ▼
Semantic Search (as above)
    │
    │ Return top 5 relevant chunks
    ▼
FastAPI Router
    │
    │ 2. Combine chunks into context
    │ 3. Call AIService.answer_question()
    ▼
AIService
    │
    │ Build prompt: "Based on context: ... Answer: ..."
    ▼
Google Gemini API
    │
    │ Generate answer based on context
    ▼
FastAPI Router
    │
    │ Return {answer, sources: [...]}
    ▼
Frontend displays answer with sources
```

## Database Schema

```sql
┌─────────────────────────────────────────────────────────────┐
│                          papers                             │
├─────────────────────────────────────────────────────────────┤
│ id                 SERIAL PRIMARY KEY                       │
│ title              VARCHAR NOT NULL                         │
│ authors            VARCHAR                                  │
│ year               INTEGER                                  │
│ source             VARCHAR                                  │
│ source_url         VARCHAR                                  │
│ raw_text           TEXT                                     │
│ abstract           TEXT                                     │
│ ai_summary         TEXT                                     │
│ ai_key_points      JSON                                     │
│ ai_tags            JSON                                     │
│ status             ENUM (unread, skimming, deep read, ...)  │
│ created_at         TIMESTAMP                                │
│ updated_at         TIMESTAMP                                │
│ last_touched       TIMESTAMP                                │
└─────────────────────────────────────────────────────────────┘
                              │
                              │ 1:N
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                           notes                             │
├─────────────────────────────────────────────────────────────┤
│ id                 SERIAL PRIMARY KEY                       │
│ paper_id           INTEGER REFERENCES papers(id)            │
│ title              VARCHAR NOT NULL                         │
│ content            TEXT NOT NULL                            │
│ ai_structured_content JSON                                  │
│ ai_generated       BOOLEAN                                  │
│ tags               JSON                                     │
│ created_at         TIMESTAMP                                │
│ updated_at         TIMESTAMP                                │
└─────────────────────────────────────────────────────────────┘
                              │
                              │ 1:N
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                        embeddings                           │
├─────────────────────────────────────────────────────────────┤
│ id                 SERIAL PRIMARY KEY                       │
│ entity_type        VARCHAR (paper, note, paragraph)         │
│ entity_id          INTEGER                                  │
│ paper_id           INTEGER REFERENCES papers(id)            │
│ note_id            INTEGER REFERENCES notes(id)             │
│ text_chunk         TEXT NOT NULL                            │
│ chunk_index        INTEGER                                  │
│ vector             VECTOR(768)  -- pgvector type            │
│ model_name         VARCHAR                                  │
│ created_at         TIMESTAMP                                │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                       experiments                           │
├─────────────────────────────────────────────────────────────┤
│ id                 SERIAL PRIMARY KEY                       │
│ name               VARCHAR NOT NULL                         │
│ description        TEXT                                     │
│ model_name         VARCHAR NOT NULL                         │
│ config_json        JSON                                     │
│ metrics_json       JSON                                     │
│ status             ENUM (pending, running, completed, ...)  │
│ created_at         TIMESTAMP                                │
│ updated_at         TIMESTAMP                                │
│ completed_at       TIMESTAMP                                │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│                          models                             │
├─────────────────────────────────────────────────────────────┤
│ id                 SERIAL PRIMARY KEY                       │
│ name               VARCHAR UNIQUE NOT NULL                  │
│ provider           VARCHAR NOT NULL                         │
│ model_type         VARCHAR (cloud, local)                   │
│ description        TEXT                                     │
│ config_json        JSON                                     │
│ use_cases          JSON                                     │
│ performance_metrics JSON                                    │
│ cost               VARCHAR                                  │
│ is_active          BOOLEAN                                  │
│ created_at         TIMESTAMP                                │
│ updated_at         TIMESTAMP                                │
└─────────────────────────────────────────────────────────────┘
```

## Component Architecture

### Frontend Components

```
app/
├── layout.tsx                    # Root layout
├── page.tsx                      # Home (redirects to /dashboard)
│
├── dashboard/
│   └── page.tsx                  # Dashboard page
│       ├── <AppSidebar>          # Navigation
│       ├── <SiteHeader>          # Top header
│       ├── <SectionCards>        # Metric cards
│       ├── <ChartAreaInteractive> # Charts
│       └── <DataTable>           # Papers table
│
├── papers/
│   └── page.tsx                  # Papers page
│       ├── <AppSidebar>
│       ├── <SiteHeader>
│       └── <Table>               # Papers list
│
├── notes/
│   └── page.tsx                  # Notes page
│       ├── <AppSidebar>
│       ├── <SiteHeader>
│       └── <Card>[]              # Notes grid
│
├── experiments/
│   └── page.tsx                  # Experiments page
│       ├── <AppSidebar>
│       ├── <SiteHeader>
│       ├── <Card>[]              # Summary cards
│       └── <Table>               # Experiments table
│
└── models/
    └── page.tsx                  # Models page
        ├── <AppSidebar>
        ├── <SiteHeader>
        └── <Card>[]              # Models grid (cloud/local)
```

### Backend Modules

```
app/
├── main.py                       # FastAPI app
│   ├── CORS middleware
│   ├── Router includes
│   └── Startup events
│
├── routers/
│   ├── papers.py                 # Papers endpoints
│   ├── notes.py                  # Notes endpoints
│   ├── experiments.py            # Experiments endpoints
│   ├── models.py                 # Models endpoints
│   └── search.py                 # Search endpoints
│
├── services/
│   └── ai_service.py             # AI integration
│       ├── generate_summary_gemini()
│       ├── generate_summary_ollama()
│       ├── generate_embeddings_gemini()
│       ├── generate_embeddings_ollama()
│       └── answer_question()
│
├── models.py                     # SQLAlchemy models
│   ├── Paper
│   ├── Note
│   ├── Experiment
│   ├── Model
│   └── Embedding
│
├── schemas.py                    # Pydantic schemas
│   ├── PaperCreate, PaperResponse
│   ├── NoteCreate, NoteResponse
│   ├── ExperimentCreate, ExperimentResponse
│   ├── ModelCreate, ModelResponse
│   └── SearchRequest, SearchResponse
│
├── database.py                   # Database setup
│   ├── engine
│   ├── SessionLocal
│   └── get_db()
│
└── config.py                     # Configuration
    └── Settings (from .env)
```

## Technology Stack Details

### Frontend
- **Next.js 15**: React framework with App Router
- **React 19**: Latest React with Server Components
- **TypeScript 5**: Type safety
- **shadcn/ui**: UI component library
- **Tailwind CSS 4**: Utility-first CSS
- **Tabler Icons**: Icon library
- **Recharts**: Charting library
- **TanStack Table**: Table library

### Backend
- **FastAPI 0.115**: Modern Python web framework
- **SQLAlchemy 2.0**: SQL toolkit and ORM
- **Pydantic 2.9**: Data validation
- **psycopg2**: PostgreSQL adapter
- **pgvector 0.3**: Vector similarity search
- **httpx**: Async HTTP client
- **uvicorn**: ASGI server

### AI/LLM
- **google-generativeai 0.8**: Gemini SDK
- **langchain 0.3**: LLM framework
- **langchain-google-genai 2.0**: Gemini integration
- **langgraph 0.2**: Agent workflows

### Database
- **PostgreSQL 16**: Relational database
- **pgvector**: Vector similarity extension
- **768-dim vectors**: For embeddings

### DevOps
- **Docker**: Containerization
- **Docker Compose**: Multi-container orchestration

## Deployment Architecture

```
Production Deployment Options:

Frontend (Next.js)
├── Vercel (recommended)
├── Netlify
├── AWS Amplify
└── Self-hosted (Node.js)

Backend (FastAPI)
├── Render
├── Railway
├── AWS (ECS/Lambda)
├── Google Cloud Run
└── Self-hosted (Docker)

Database (PostgreSQL + pgvector)
├── Supabase (has pgvector)
├── Neon (has pgvector)
├── AWS RDS
└── Self-hosted

AI Models
├── Google Gemini (cloud)
└── Ollama (local/self-hosted)
```

## Security Considerations

```
✅ Implemented:
- Environment variables for secrets
- CORS configuration
- Input validation with Pydantic
- SQL injection protection (SQLAlchemy)
- Type safety (TypeScript + Pydantic)

🔒 Production Recommendations:
- Add authentication (OAuth, JWT)
- Rate limiting
- API key rotation
- HTTPS enforcement
- Database encryption
- Secrets management (Vault, AWS Secrets)
```

## Performance Optimizations

```
✅ Implemented:
- Database connection pooling
- Async API calls (httpx)
- Vector indexing (pgvector)
- Efficient queries (SQLAlchemy)

🚀 Future Optimizations:
- Redis caching
- CDN for frontend
- Database read replicas
- Batch embedding generation
- Query result caching
```

---

This architecture provides a solid foundation for a personal AI research hub with room for growth and customization.

