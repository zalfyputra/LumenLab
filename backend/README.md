# LumenLab Backend

FastAPI backend for the LumenLab Personal AI Research Hub.

## Features

- **Papers Management**: Store and manage research papers with AI-generated summaries
- **Notes System**: Create notes linked to papers with AI assistance
- **Experiment Tracking**: Track LangGraph/agent experiments with metrics
- **Model Management**: Configure and manage Gemini and Ollama models
- **Semantic Search**: Vector-based search across papers and notes using pgvector
- **Q&A System**: Ask questions about your research library

## Tech Stack

- **FastAPI**: Modern Python web framework
- **PostgreSQL + pgvector**: Database with vector similarity search
- **SQLAlchemy**: ORM for database operations
- **Google Gemini**: Cloud LLM for summarization and embeddings
- **Ollama**: Local LLM support for privacy-sensitive tasks
- **LangChain/LangGraph**: LLM orchestration and agent workflows

## Setup

### Prerequisites

1. Python 3.10+
2. PostgreSQL with pgvector extension
3. Google AI API key (for Gemini)
4. Ollama (optional, for local models)

### Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up PostgreSQL with pgvector:
```sql
CREATE DATABASE lumenlab;
\c lumenlab
CREATE EXTENSION vector;
```

3. Create `.env` file:
```bash
cp .env.example .env
# Edit .env with your configuration
```

4. Run the server:
```bash
python -m app.main
# Or with uvicorn:
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

## API Documentation

Once the server is running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## API Endpoints

### Papers
- `GET /papers/` - List all papers
- `GET /papers/{id}` - Get paper by ID
- `POST /papers/` - Create new paper
- `PATCH /papers/{id}` - Update paper
- `DELETE /papers/{id}` - Delete paper
- `POST /papers/{id}/summarize` - Generate AI summary

### Notes
- `GET /notes/` - List all notes
- `GET /notes/{id}` - Get note by ID
- `POST /notes/` - Create new note
- `PATCH /notes/{id}` - Update note
- `DELETE /notes/{id}` - Delete note

### Experiments
- `GET /experiments/` - List all experiments
- `GET /experiments/{id}` - Get experiment by ID
- `POST /experiments/` - Create new experiment
- `PATCH /experiments/{id}` - Update experiment
- `DELETE /experiments/{id}` - Delete experiment

### Models
- `GET /models/` - List all models
- `GET /models/{id}` - Get model by ID
- `POST /models/` - Create new model
- `PATCH /models/{id}` - Update model
- `DELETE /models/{id}` - Delete model

### Search
- `POST /search/semantic` - Semantic search across papers and notes
- `POST /search/qa` - Ask questions about your research

## Environment Variables

```bash
# Database
DATABASE_URL=postgresql://user:password@localhost:5432/lumenlab

# Google AI
GOOGLE_API_KEY=your_gemini_api_key

# Ollama
OLLAMA_BASE_URL=http://localhost:11434

# API
API_HOST=0.0.0.0
API_PORT=8000
DEBUG=True
```

## Database Models

### Paper
- Stores research papers with metadata
- AI-generated summaries, key points, and tags
- Reading status tracking
- Vector embeddings for semantic search

### Note
- User notes and AI-generated notes
- Can be linked to papers
- Supports AI structuring and cleanup

### Experiment
- Track LangGraph/agent experiments
- Store configuration and metrics
- Monitor experiment status

### Model
- Configure AI models (Gemini, Ollama)
- Track usage and performance
- Manage cloud and local models

### Embedding
- Vector embeddings for semantic search
- Supports papers, paragraphs, and notes
- Uses pgvector for similarity search

## Usage Examples

### Import a Paper
```bash
curl -X POST "http://localhost:8000/papers/" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Attention Is All You Need",
    "authors": "Vaswani et al.",
    "year": 2017,
    "abstract": "The dominant sequence transduction models..."
  }'
```

### Generate AI Summary
```bash
curl -X POST "http://localhost:8000/papers/1/summarize?model=gemini"
```

### Semantic Search
```bash
curl -X POST "http://localhost:8000/search/semantic" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "transformer architecture",
    "limit": 5
  }'
```

### Ask a Question
```bash
curl -X POST "http://localhost:8000/search/qa" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "What are the main components of the Transformer?",
    "model": "gemini"
  }'
```

## Development

### Database Migrations

Using Alembic for database migrations:

```bash
# Create a migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head

# Rollback
alembic downgrade -1
```

### Running Tests

```bash
pytest
```

## License

MIT

