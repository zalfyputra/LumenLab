# LumenLab Quick Start Guide

Get LumenLab up and running in 5 minutes!

## Prerequisites

- Docker & Docker Compose (easiest option)
- OR: Node.js 18+, Python 3.10+, PostgreSQL 14+

## Option 1: Docker (Recommended)

### 1. Clone and Configure

```bash
git clone <repository-url>
cd lumenlab

# Set your Google AI API key
export GOOGLE_API_KEY="your_gemini_api_key_here"
```

### 2. Start Everything

```bash
docker-compose up -d
```

This will start:
- PostgreSQL with pgvector (port 5432)
- FastAPI backend (port 8000)
- Next.js frontend (port 3000)

### 3. Seed Sample Data

```bash
docker-compose exec backend python seed_data.py
```

### 4. Open LumenLab

Visit [http://localhost:3000](http://localhost:3000)

## Option 2: Manual Setup

### 1. Set Up PostgreSQL

```bash
# Install PostgreSQL and pgvector
# macOS:
brew install postgresql pgvector

# Start PostgreSQL
brew services start postgresql

# Create database
createdb lumenlab
psql lumenlab -c "CREATE EXTENSION vector;"
```

### 2. Set Up Backend

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cat > .env << EOF
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/lumenlab
GOOGLE_API_KEY=your_gemini_api_key_here
OLLAMA_BASE_URL=http://localhost:11434
API_HOST=0.0.0.0
API_PORT=8000
DEBUG=True
EOF

# Seed sample data
python seed_data.py

# Run the server
python -m app.main
```

Backend will be available at [http://localhost:8000](http://localhost:8000)

### 3. Set Up Frontend

```bash
cd frontend

# Install dependencies
npm install

# Configure environment
cat > .env.local << EOF
NEXT_PUBLIC_API_URL=http://localhost:8000
EOF

# Run the development server
npm run dev
```

Frontend will be available at [http://localhost:3000](http://localhost:3000)

## Optional: Install Ollama (Local Models)

For privacy-focused local AI:

```bash
# macOS/Linux
curl -fsSL https://ollama.com/install.sh | sh

# Pull models
ollama pull llama3.1
ollama pull nomic-embed-text
```

## First Steps

### 1. Explore the Dashboard

Visit [http://localhost:3000/dashboard](http://localhost:3000/dashboard) to see:
- Total papers and reading time
- Active experiments
- Models in use

### 2. Browse Papers

Go to [http://localhost:3000/papers](http://localhost:3000/papers) to see sample papers with AI-generated summaries.

### 3. Try the API

```bash
# List papers
curl http://localhost:8000/papers/

# Get API docs
open http://localhost:8000/docs
```

### 4. Add Your First Paper

```bash
curl -X POST "http://localhost:8000/papers/" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "My Research Paper",
    "authors": "Your Name",
    "year": 2024,
    "abstract": "This is my paper about..."
  }'
```

### 5. Generate AI Summary

```bash
# Replace {paper_id} with the ID from step 4
curl -X POST "http://localhost:8000/papers/{paper_id}/summarize?model=gemini"
```

### 6. Try Semantic Search

```bash
curl -X POST "http://localhost:8000/search/semantic" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "transformer architecture",
    "limit": 5
  }'
```

### 7. Ask a Question

```bash
curl -X POST "http://localhost:8000/search/qa" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "What are the key components of the Transformer?",
    "model": "gemini"
  }'
```

## Troubleshooting

### Backend won't start

- Check PostgreSQL is running: `pg_isready`
- Check database exists: `psql -l | grep lumenlab`
- Check environment variables in `.env`

### Frontend won't start

- Check Node.js version: `node --version` (should be 18+)
- Clear cache: `rm -rf .next node_modules && npm install`
- Check backend is running: `curl http://localhost:8000/health`

### Docker issues

- Check Docker is running: `docker ps`
- View logs: `docker-compose logs -f`
- Restart: `docker-compose restart`

### Gemini API errors

- Check API key is set correctly
- Verify API key at [https://aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)
- Check rate limits

## Next Steps

1. **Import your papers**: Add PDFs or arXiv links
2. **Create notes**: Document your insights
3. **Run experiments**: Track your AI experiments
4. **Configure models**: Add more models (Ollama, custom)
5. **Explore semantic search**: Find related papers and notes

## Getting Help

- **API Documentation**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **GitHub Issues**: Report bugs and request features
- **README**: Full documentation in the main README.md

## Stopping Services

### Docker
```bash
docker-compose down
```

### Manual
```bash
# Stop backend (Ctrl+C in terminal)
# Stop frontend (Ctrl+C in terminal)
# Stop PostgreSQL
brew services stop postgresql
```

---

Happy researching! 🚀

