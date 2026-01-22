from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app import models
from app.services.ingestion import ingestion_service
from app.schemas import health as schemas

router = APIRouter()

@router.post("/ingestion/sync/{user_id}", response_model=schemas.HealthMetrics)
def sync_wearable_data(user_id: int, provider: str = "fitbit", db: Session = Depends(get_db)):
    """
    Trigger a sync for a specific user and provider.
    """
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # 1. Fetch raw data (Simulated)
    raw_data = ingestion_service.mock_sync_provider(provider)
    
    # 2. Normalize
    normalized_data = ingestion_service.normalize_fitbit_data(raw_data)
    
    # 3. Calculate Activity Score (Reuse logic or move to service)
    activity_s = (normalized_data.steps / 10000) * 10 
    activity_s = min(max(activity_s, 0), 10)

    # 4. Save to DB
    db_metric = models.HealthMetrics(
        **normalized_data.dict(),
        user_id=user_id,
        activity_score=activity_s
    )
    db.add(db_metric)
    db.commit()
    db.refresh(db_metric)
    
    return db_metric
