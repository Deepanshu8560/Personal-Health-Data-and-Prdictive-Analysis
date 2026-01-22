from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app import models
from app.schemas import health as schemas

router = APIRouter()

@router.post("/users/", response_model=schemas.User)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    new_user = models.User(username=user.username, email=user.email)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.post("/users/{user_id}/metrics/", response_model=schemas.HealthMetrics)
def create_metric(user_id: int, metric: schemas.HealthMetricsCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
        
    # Simple logic for activity score (placeholder)
    activity_s = (metric.steps / 10000) * 10 
    
    db_metric = models.HealthMetrics(
        **metric.dict(), 
        user_id=user_id,
        activity_score=activity_s
    )
    db.add(db_metric)
    db.commit()
    db.refresh(db_metric)
    return db_metric

@router.get("/users/{user_id}/metrics/", response_model=List[schemas.HealthMetrics])
def read_metrics(user_id: int, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    metrics = db.query(models.HealthMetrics).filter(models.HealthMetrics.user_id == user_id).offset(skip).limit(limit).all()
    return metrics
