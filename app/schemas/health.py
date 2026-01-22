from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional

class HealthMetricsBase(BaseModel):
    steps: int = 0
    calories_burned: float = 0.0
    sleep_hours: float = 0.0
    heart_rate_avg: float = 0.0
    
class HealthMetricsCreate(HealthMetricsBase):
    pass

class HealthMetrics(HealthMetricsBase):
    id: int
    user_id: int
    timestamp: datetime
    activity_score: float

    class Config:
        from_attributes = True

class UserBase(BaseModel):
    username: str
    email: str

class UserCreate(UserBase):
    pass

class User(UserBase):
    id: int
    metrics: List[HealthMetrics] = []

    class Config:
        from_attributes = True
