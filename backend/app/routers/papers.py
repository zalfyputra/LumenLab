from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime

from app.database import get_db
from app.models import Paper, PaperStatus
from app.schemas import PaperCreate, PaperUpdate, PaperResponse
from app.services.ai_service import ai_service

router = APIRouter(prefix="/papers", tags=["papers"])


@router.get("/", response_model=List[PaperResponse])
def get_papers(
    skip: int = 0,
    limit: int = 100,
    status: str = None,
    db: Session = Depends(get_db)
):
    """Get all papers with optional filtering"""
    query = db.query(Paper)
    
    if status:
        query = query.filter(Paper.status == status)
    
    papers = query.offset(skip).limit(limit).all()
    return papers


@router.get("/{paper_id}", response_model=PaperResponse)
def get_paper(paper_id: int, db: Session = Depends(get_db)):
    """Get a specific paper by ID"""
    paper = db.query(Paper).filter(Paper.id == paper_id).first()
    
    if not paper:
        raise HTTPException(status_code=404, detail="Paper not found")
    
    return paper


@router.post("/", response_model=PaperResponse, status_code=status.HTTP_201_CREATED)
def create_paper(paper: PaperCreate, db: Session = Depends(get_db)):
    """Create a new paper"""
    db_paper = Paper(
        title=paper.title,
        authors=paper.authors,
        year=paper.year,
        source=paper.source,
        source_url=paper.source_url,
        abstract=paper.abstract,
        raw_text=paper.raw_text,
        status=PaperStatus.UNREAD,
        last_touched=datetime.utcnow()
    )
    
    db.add(db_paper)
    db.commit()
    db.refresh(db_paper)
    
    return db_paper


@router.patch("/{paper_id}", response_model=PaperResponse)
def update_paper(
    paper_id: int,
    paper_update: PaperUpdate,
    db: Session = Depends(get_db)
):
    """Update a paper"""
    paper = db.query(Paper).filter(Paper.id == paper_id).first()
    
    if not paper:
        raise HTTPException(status_code=404, detail="Paper not found")
    
    update_data = paper_update.model_dump(exclude_unset=True)
    
    for field, value in update_data.items():
        setattr(paper, field, value)
    
    paper.last_touched = datetime.utcnow()
    
    db.commit()
    db.refresh(paper)
    
    return paper


@router.delete("/{paper_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_paper(paper_id: int, db: Session = Depends(get_db)):
    """Delete a paper"""
    paper = db.query(Paper).filter(Paper.id == paper_id).first()
    
    if not paper:
        raise HTTPException(status_code=404, detail="Paper not found")
    
    db.delete(paper)
    db.commit()
    
    return None


@router.post("/{paper_id}/summarize", response_model=PaperResponse)
async def summarize_paper(
    paper_id: int,
    model: str = "gemini",
    db: Session = Depends(get_db)
):
    """Generate AI summary for a paper"""
    paper = db.query(Paper).filter(Paper.id == paper_id).first()
    
    if not paper:
        raise HTTPException(status_code=404, detail="Paper not found")
    
    if not paper.raw_text and not paper.abstract:
        raise HTTPException(status_code=400, detail="Paper has no text to summarize")
    
    # Use abstract or raw_text
    text = paper.abstract or paper.raw_text[:8000]
    
    # Generate summary
    if model == "gemini":
        result = await ai_service.generate_summary_gemini(text)
    else:
        result = await ai_service.generate_summary_ollama(text)
    
    # Update paper
    paper.ai_summary = result.get("summary")
    paper.ai_key_points = result.get("key_points")
    paper.ai_tags = result.get("tags")
    paper.last_touched = datetime.utcnow()
    
    db.commit()
    db.refresh(paper)
    
    return paper

