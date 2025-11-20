from sqlalchemy import Column, Integer, String, Text, DateTime, JSON, ForeignKey, Enum as SQLEnum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from pgvector.sqlalchemy import Vector
from datetime import datetime
import enum

from app.database import Base


class PaperStatus(str, enum.Enum):
    """Paper reading status"""
    UNREAD = "unread"
    SKIMMING = "skimming"
    DEEP_READ = "deep read"
    REVISITED = "revisited"


class ExperimentStatus(str, enum.Enum):
    """Experiment status"""
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"


class Paper(Base):
    """Research paper model"""
    __tablename__ = "papers"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False, index=True)
    authors = Column(String)
    year = Column(Integer)
    source = Column(String)  # arXiv, PDF, URL, etc.
    source_url = Column(String)
    
    # Content
    raw_text = Column(Text)
    abstract = Column(Text)
    
    # AI-generated fields
    ai_summary = Column(Text)
    ai_key_points = Column(JSON)  # List of key points
    ai_tags = Column(JSON)  # List of tags/topics
    
    # Status
    status = Column(SQLEnum(PaperStatus), default=PaperStatus.UNREAD)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    last_touched = Column(DateTime(timezone=True))
    
    # Relationships
    notes = relationship("Note", back_populates="paper", cascade="all, delete-orphan")
    embeddings = relationship("Embedding", back_populates="paper", cascade="all, delete-orphan")


class Note(Base):
    """User notes and AI-generated notes"""
    __tablename__ = "notes"

    id = Column(Integer, primary_key=True, index=True)
    paper_id = Column(Integer, ForeignKey("papers.id"), nullable=True)
    
    # Content
    title = Column(String, nullable=False)
    content = Column(Text, nullable=False)
    ai_structured_content = Column(JSON)  # AI-cleaned/structured version
    
    # Metadata
    ai_generated = Column(Integer, default=0)  # 0 = user, 1 = AI
    tags = Column(JSON)  # List of tags
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    paper = relationship("Paper", back_populates="notes")
    embeddings = relationship("Embedding", back_populates="note", cascade="all, delete-orphan")


class Experiment(Base):
    """Experiment tracking for LangGraph/agent runs"""
    __tablename__ = "experiments"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, index=True)
    description = Column(Text)
    
    # Model configuration
    model_name = Column(String, nullable=False)
    config_json = Column(JSON)  # Model parameters, prompts, etc.
    
    # Metrics
    metrics_json = Column(JSON)  # Accuracy, latency, etc.
    
    # Status
    status = Column(SQLEnum(ExperimentStatus), default=ExperimentStatus.PENDING)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    completed_at = Column(DateTime(timezone=True))


class Model(Base):
    """AI model configurations"""
    __tablename__ = "models"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, unique=True, index=True)
    provider = Column(String, nullable=False)  # "gemini", "ollama", etc.
    model_type = Column(String, nullable=False)  # "cloud", "local"
    
    # Configuration
    description = Column(Text)
    config_json = Column(JSON)  # API keys, endpoints, parameters
    
    # Metadata
    use_cases = Column(JSON)  # List of use cases
    performance_metrics = Column(JSON)  # Speed, quality ratings
    cost = Column(String)
    
    # Status
    is_active = Column(Integer, default=1)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())


class Embedding(Base):
    """Vector embeddings for semantic search"""
    __tablename__ = "embeddings"

    id = Column(Integer, primary_key=True, index=True)
    
    # Entity reference
    entity_type = Column(String, nullable=False)  # "paper", "paragraph", "note"
    entity_id = Column(Integer, nullable=False)
    paper_id = Column(Integer, ForeignKey("papers.id"), nullable=True)
    note_id = Column(Integer, ForeignKey("notes.id"), nullable=True)
    
    # Content
    text_chunk = Column(Text, nullable=False)
    chunk_index = Column(Integer, default=0)
    
    # Vector
    vector = Column(Vector(768))  # Adjust dimension based on embedding model
    
    # Metadata
    model_name = Column(String)  # Which embedding model was used
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    paper = relationship("Paper", back_populates="embeddings")
    note = relationship("Note", back_populates="embeddings")

