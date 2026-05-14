from sqlalchemy import Column, Integer, String, Float, DateTime, Enum, ForeignKey, Text
from sqlalchemy.dialects.postgresql import JSON
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base
import enum

class MissionStatus(str, enum.Enum):
    PENDING = "pending"
    ACTIVE = "active"
    COMPLETED = "completed"
    CANCELLED = "cancelled"

class Mission(Base):
    __tablename__ = "missions"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text)
    coordinates = Column(String)  # "lat,lon" format
    duration_minutes = Column(Integer, default=30)
    status = Column(Enum(MissionStatus), default=MissionStatus.PENDING)
    
    # Foreign keys
    assigned_drone_id = Column(Integer, ForeignKey("drones.id"), nullable=True)
    pilot_id = Column(Integer, nullable=False)  # user_id from auth service
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    started_at = Column(DateTime(timezone=True), nullable=True)
    completed_at = Column(DateTime(timezone=True), nullable=True)
    
    # Report data (JSON field for PostgreSQL)
    report_data = Column(JSON, nullable=True)
    
    # Relationships
    drone = relationship("Drone")