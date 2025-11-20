from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List, Dict, Any


# Paper Schemas
class PaperBase(BaseModel):
    title: str
    authors: Optional[str] = None
    year: Optional[int] = None
    source: Optional[str] = None
    source_url: Optional[str] = None
    abstract: Optional[str] = None


class PaperCreate(PaperBase):
    raw_text: Optional[str] = None


class PaperUpdate(BaseModel):
    title: Optional[str] = None
    status: Optional[str] = None
    ai_summary: Optional[str] = None
    ai_key_points: Optional[List[str]] = None
    ai_tags: Optional[List[str]] = None


class PaperResponse(PaperBase):
    id: int
    ai_summary: Optional[str] = None
    ai_key_points: Optional[List[str]] = None
    ai_tags: Optional[List[str]] = None
    status: str
    created_at: datetime
    last_touched: Optional[datetime] = None

    class Config:
        from_attributes = True


# Note Schemas
class NoteBase(BaseModel):
    title: str
    content: str
    paper_id: Optional[int] = None


class NoteCreate(NoteBase):
    tags: Optional[List[str]] = None


class NoteUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    ai_structured_content: Optional[Dict[str, Any]] = None
    tags: Optional[List[str]] = None


class NoteResponse(NoteBase):
    id: int
    ai_generated: bool
    ai_structured_content: Optional[Dict[str, Any]] = None
    tags: Optional[List[str]] = None
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


# Experiment Schemas
class ExperimentBase(BaseModel):
    name: str
    description: Optional[str] = None
    model_name: str


class ExperimentCreate(ExperimentBase):
    config_json: Optional[Dict[str, Any]] = None


class ExperimentUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    metrics_json: Optional[Dict[str, Any]] = None


class ExperimentResponse(ExperimentBase):
    id: int
    config_json: Optional[Dict[str, Any]] = None
    metrics_json: Optional[Dict[str, Any]] = None
    status: str
    created_at: datetime
    completed_at: Optional[datetime] = None

    class Config:
        from_attributes = True


# Model Schemas
class ModelBase(BaseModel):
    name: str
    provider: str
    model_type: str
    description: Optional[str] = None


class ModelCreate(ModelBase):
    config_json: Optional[Dict[str, Any]] = None
    use_cases: Optional[List[str]] = None
    performance_metrics: Optional[Dict[str, Any]] = None
    cost: Optional[str] = None


class ModelUpdate(BaseModel):
    description: Optional[str] = None
    config_json: Optional[Dict[str, Any]] = None
    is_active: Optional[bool] = None


class ModelResponse(ModelBase):
    id: int
    config_json: Optional[Dict[str, Any]] = None
    use_cases: Optional[List[str]] = None
    performance_metrics: Optional[Dict[str, Any]] = None
    cost: Optional[str] = None
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True


# AI Request/Response Schemas
class SummarizePaperRequest(BaseModel):
    paper_id: int
    model: Optional[str] = "gemini"


class SummarizePaperResponse(BaseModel):
    summary: str
    key_points: List[str]
    tags: List[str]


class SemanticSearchRequest(BaseModel):
    query: str
    limit: int = Field(default=10, ge=1, le=50)
    entity_types: Optional[List[str]] = None  # ["paper", "note"]


class SemanticSearchResult(BaseModel):
    entity_type: str
    entity_id: int
    title: str
    text_chunk: str
    similarity_score: float


class SemanticSearchResponse(BaseModel):
    results: List[SemanticSearchResult]


class QuestionAnswerRequest(BaseModel):
    question: str
    context_limit: int = Field(default=5, ge=1, le=20)
    model: Optional[str] = "gemini"


class QuestionAnswerResponse(BaseModel):
    answer: str
    sources: List[Dict[str, Any]]

