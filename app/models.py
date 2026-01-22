from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    
    metrics = relationship("HealthMetrics", back_populates="user")

class HealthMetrics(Base):
    __tablename__ = "health_metrics"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    timestamp = Column(DateTime, default=datetime.utcnow)
    
    steps = Column(Integer, default=0)
    calories_burned = Column(Float, default=0.0)
    sleep_hours = Column(Float, default=0.0)
    heart_rate_avg = Column(Float, default=0.0)
    activity_score = Column(Float, default=0.0) # Calculated or fetched
    
    user = relationship("User", back_populates="metrics")
