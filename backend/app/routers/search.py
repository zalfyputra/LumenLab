from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from typing import List

from app.database import get_db
from app.models import Embedding, Paper, Note
from app.schemas import (
    SemanticSearchRequest,
    SemanticSearchResponse,
    SemanticSearchResult,
    QuestionAnswerRequest,
    QuestionAnswerResponse
)
from app.services.ai_service import ai_service

router = APIRouter(prefix="/search", tags=["search"])


@router.post("/semantic", response_model=SemanticSearchResponse)
async def semantic_search(
    request: SemanticSearchRequest,
    db: Session = Depends(get_db)
):
    """Perform semantic search across papers and notes"""
    
    # Generate query embedding
    query_embeddings = await ai_service.generate_embeddings_gemini([request.query])
    query_embedding = query_embeddings[0]
    
    # Convert to string format for pgvector
    embedding_str = "[" + ",".join(map(str, query_embedding)) + "]"
    
    # Build query with entity type filter
    entity_filter = ""
    if request.entity_types:
        entity_filter = f"AND entity_type IN ({','.join([f\"'{t}\"' for t in request.entity_types])})"
    
    # Perform vector similarity search
    query_sql = text(f"""
        SELECT 
            e.entity_type,
            e.entity_id,
            e.text_chunk,
            1 - (e.vector <=> :embedding::vector) as similarity
        FROM embeddings e
        WHERE 1=1 {entity_filter}
        ORDER BY e.vector <=> :embedding::vector
        LIMIT :limit
    """)
    
    results = db.execute(
        query_sql,
        {"embedding": embedding_str, "limit": request.limit}
    ).fetchall()
    
    # Enrich results with titles
    search_results = []
    for row in results:
        entity_type, entity_id, text_chunk, similarity = row
        
        # Get title based on entity type
        title = ""
        if entity_type == "paper":
            paper = db.query(Paper).filter(Paper.id == entity_id).first()
            title = paper.title if paper else "Unknown Paper"
        elif entity_type == "note":
            note = db.query(Note).filter(Note.id == entity_id).first()
            title = note.title if note else "Unknown Note"
        
        search_results.append(
            SemanticSearchResult(
                entity_type=entity_type,
                entity_id=entity_id,
                title=title,
                text_chunk=text_chunk,
                similarity_score=float(similarity)
            )
        )
    
    return SemanticSearchResponse(results=search_results)


@router.post("/qa", response_model=QuestionAnswerResponse)
async def question_answer(
    request: QuestionAnswerRequest,
    db: Session = Depends(get_db)
):
    """Answer a question using semantic search and LLM"""
    
    # First, perform semantic search to get relevant context
    search_request = SemanticSearchRequest(
        query=request.question,
        limit=request.context_limit
    )
    
    search_response = await semantic_search(search_request, db)
    
    if not search_response.results:
        raise HTTPException(status_code=404, detail="No relevant context found")
    
    # Extract text chunks and sources
    context_chunks = [r.text_chunk for r in search_response.results]
    sources = [
        {
            "entity_type": r.entity_type,
            "entity_id": r.entity_id,
            "title": r.title,
            "similarity_score": r.similarity_score
        }
        for r in search_response.results
    ]
    
    # Generate answer using AI
    answer = await ai_service.answer_question(
        question=request.question,
        context_chunks=context_chunks,
        model=request.model
    )
    
    return QuestionAnswerResponse(
        answer=answer,
        sources=sources
    )

