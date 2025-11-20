#!/bin/bash

# LumenLab Setup Script
# This script helps you set up LumenLab quickly

set -e

echo "🔬 LumenLab Setup Script"
echo "========================"
echo ""

# Check prerequisites
echo "📋 Checking prerequisites..."

# Check Docker
if command -v docker &> /dev/null; then
    echo "✅ Docker found"
    DOCKER_AVAILABLE=true
else
    echo "⚠️  Docker not found (optional)"
    DOCKER_AVAILABLE=false
fi

# Check Node.js
if command -v node &> /dev/null; then
    NODE_VERSION=$(node --version)
    echo "✅ Node.js found ($NODE_VERSION)"
    NODE_AVAILABLE=true
else
    echo "❌ Node.js not found (required for manual setup)"
    NODE_AVAILABLE=false
fi

# Check Python
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    echo "✅ Python found ($PYTHON_VERSION)"
    PYTHON_AVAILABLE=true
else
    echo "❌ Python not found (required for manual setup)"
    PYTHON_AVAILABLE=false
fi

# Check PostgreSQL
if command -v psql &> /dev/null; then
    POSTGRES_VERSION=$(psql --version)
    echo "✅ PostgreSQL found ($POSTGRES_VERSION)"
    POSTGRES_AVAILABLE=true
else
    echo "⚠️  PostgreSQL not found (required for manual setup)"
    POSTGRES_AVAILABLE=false
fi

echo ""

# Ask for setup method
if [ "$DOCKER_AVAILABLE" = true ]; then
    echo "🐳 Docker Setup (Recommended)"
    echo "1. Use Docker Compose (easiest)"
    echo ""
fi

if [ "$NODE_AVAILABLE" = true ] && [ "$PYTHON_AVAILABLE" = true ]; then
    echo "🛠️  Manual Setup"
    echo "2. Set up manually (more control)"
    echo ""
fi

read -p "Choose setup method (1 or 2): " SETUP_METHOD

if [ "$SETUP_METHOD" = "1" ]; then
    echo ""
    echo "🐳 Setting up with Docker..."
    echo ""
    
    # Check if .env exists
    if [ ! -f ".env" ]; then
        echo "📝 Creating .env file..."
        read -p "Enter your Google AI API key (or press Enter to skip): " GOOGLE_KEY
        
        cat > .env << EOF
GOOGLE_API_KEY=${GOOGLE_KEY:-your_gemini_api_key_here}
EOF
        echo "✅ .env file created"
    else
        echo "✅ .env file already exists"
    fi
    
    echo ""
    echo "🚀 Starting services with Docker Compose..."
    docker-compose up -d
    
    echo ""
    echo "⏳ Waiting for services to be ready..."
    sleep 10
    
    echo ""
    echo "🌱 Seeding database with sample data..."
    docker-compose exec -T backend python seed_data.py
    
    echo ""
    echo "✅ Setup complete!"
    echo ""
    echo "🎉 LumenLab is running!"
    echo "   Frontend: http://localhost:3000"
    echo "   Backend:  http://localhost:8000"
    echo "   API Docs: http://localhost:8000/docs"
    echo ""
    echo "📖 See QUICKSTART.md for next steps"
    
elif [ "$SETUP_METHOD" = "2" ]; then
    echo ""
    echo "🛠️  Manual setup..."
    echo ""
    
    # Backend setup
    echo "📦 Setting up backend..."
    cd backend
    
    if [ ! -d "venv" ]; then
        echo "Creating Python virtual environment..."
        python3 -m venv venv
    fi
    
    echo "Activating virtual environment..."
    source venv/bin/activate
    
    echo "Installing Python dependencies..."
    pip install -q -r requirements.txt
    
    if [ ! -f ".env" ]; then
        echo "Creating backend .env file..."
        read -p "Enter your Google AI API key (or press Enter to skip): " GOOGLE_KEY
        
        cat > .env << EOF
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/lumenlab
GOOGLE_API_KEY=${GOOGLE_KEY:-your_gemini_api_key_here}
OLLAMA_BASE_URL=http://localhost:11434
API_HOST=0.0.0.0
API_PORT=8000
DEBUG=True
EOF
    fi
    
    # Check PostgreSQL
    if [ "$POSTGRES_AVAILABLE" = true ]; then
        echo "Setting up database..."
        createdb lumenlab 2>/dev/null || echo "Database already exists"
        psql lumenlab -c "CREATE EXTENSION IF NOT EXISTS vector;" 2>/dev/null || true
        
        echo "Seeding database..."
        python seed_data.py
    else
        echo "⚠️  PostgreSQL not available. Please install and configure manually."
    fi
    
    cd ..
    
    # Frontend setup
    echo ""
    echo "📦 Setting up frontend..."
    cd frontend
    
    echo "Installing Node.js dependencies..."
    npm install
    
    if [ ! -f ".env.local" ]; then
        echo "Creating frontend .env.local file..."
        cat > .env.local << EOF
NEXT_PUBLIC_API_URL=http://localhost:8000
EOF
    fi
    
    cd ..
    
    echo ""
    echo "✅ Setup complete!"
    echo ""
    echo "🚀 To start LumenLab:"
    echo ""
    echo "Terminal 1 (Backend):"
    echo "  cd backend"
    echo "  source venv/bin/activate"
    echo "  python -m app.main"
    echo ""
    echo "Terminal 2 (Frontend):"
    echo "  cd frontend"
    echo "  npm run dev"
    echo ""
    echo "📖 See QUICKSTART.md for more details"
    
else
    echo "Invalid option. Exiting."
    exit 1
fi

