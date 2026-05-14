from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from enum import Enum

class DroneStatus(str, Enum):
    AVAILABLE = "available"
    FLYING = "flying"
    CHARGING = "charging"
    MAINTENANCE = "maintenance"

class DroneBase(BaseModel):
    name: str
    model: str

class DroneCreate(DroneBase):
    pass

class DroneResponse(DroneBase):
    id: int
    status: DroneStatus
    battery_level: float
    last_maintenance: datetime
    created_at: datetime

class DroneUpdateStatus(BaseModel):
    status: DroneStatus
    battery_level: Optional[float] = None