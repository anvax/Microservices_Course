from sqlalchemy import Column, Integer, String, Float, DateTime, Enum
from sqlalchemy.sql import func
from app.core.database import Base
import enum

class DroneStatus(str, enum.Enum):
    AVAILABLE = "available"
    FLYING = "flying"
    CHARGING = "charging"
    MAINTENANCE = "maintenance"

class Drone(Base):
    __tablename__ = "drones"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    model = Column(String, nullable=False)
    status = Column(Enum(DroneStatus), default=DroneStatus.AVAILABLE)
    battery_level = Column(Float, default=100.0)
    last_maintenance = Column(DateTime(timezone=True), server_default=func.now())
    created_at = Column(DateTime(timezone=True), server_default=func.now())