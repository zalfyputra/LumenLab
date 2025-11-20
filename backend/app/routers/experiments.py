from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime

from app.database import get_db
from app.models import Experiment, ExperimentStatus
from app.schemas import ExperimentCreate, ExperimentUpdate, ExperimentResponse

router = APIRouter(prefix="/experiments", tags=["experiments"])


@router.get("/", response_model=List[ExperimentResponse])
def get_experiments(
    skip: int = 0,
    limit: int = 100,
    status: str = None,
    db: Session = Depends(get_db)
):
    """Get all experiments with optional filtering"""
    query = db.query(Experiment)
    
    if status:
        query = query.filter(Experiment.status == status)
    
    experiments = query.offset(skip).limit(limit).all()
    return experiments


@router.get("/{experiment_id}", response_model=ExperimentResponse)
def get_experiment(experiment_id: int, db: Session = Depends(get_db)):
    """Get a specific experiment by ID"""
    experiment = db.query(Experiment).filter(Experiment.id == experiment_id).first()
    
    if not experiment:
        raise HTTPException(status_code=404, detail="Experiment not found")
    
    return experiment


@router.post("/", response_model=ExperimentResponse, status_code=status.HTTP_201_CREATED)
def create_experiment(experiment: ExperimentCreate, db: Session = Depends(get_db)):
    """Create a new experiment"""
    db_experiment = Experiment(
        name=experiment.name,
        description=experiment.description,
        model_name=experiment.model_name,
        config_json=experiment.config_json or {},
        status=ExperimentStatus.PENDING
    )
    
    db.add(db_experiment)
    db.commit()
    db.refresh(db_experiment)
    
    return db_experiment


@router.patch("/{experiment_id}", response_model=ExperimentResponse)
def update_experiment(
    experiment_id: int,
    experiment_update: ExperimentUpdate,
    db: Session = Depends(get_db)
):
    """Update an experiment"""
    experiment = db.query(Experiment).filter(Experiment.id == experiment_id).first()
    
    if not experiment:
        raise HTTPException(status_code=404, detail="Experiment not found")
    
    update_data = experiment_update.model_dump(exclude_unset=True)
    
    for field, value in update_data.items():
        setattr(experiment, field, value)
    
    # Set completed_at if status is completed
    if experiment.status == ExperimentStatus.COMPLETED and not experiment.completed_at:
        experiment.completed_at = datetime.utcnow()
    
    db.commit()
    db.refresh(experiment)
    
    return experiment


@router.delete("/{experiment_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_experiment(experiment_id: int, db: Session = Depends(get_db)):
    """Delete an experiment"""
    experiment = db.query(Experiment).filter(Experiment.id == experiment_id).first()
    
    if not experiment:
        raise HTTPException(status_code=404, detail="Experiment not found")
    
    db.delete(experiment)
    db.commit()
    
    return None

