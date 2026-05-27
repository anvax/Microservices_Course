from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Dict, Any
from enum import Enum

class MissionStatus(str, Enum):
    PENDING = "pending"
    ACTIVE = "active"
    COMPLETED = "completed"
    CANCELLED = "cancelled"

class MissionBase(BaseModel):
    title: str
    description: str
    coordinates: str
    duration_minutes: int = 30

class MissionCreate(MissionBase):
    pass

class MissionResponse(MissionBase):
    id: int
    status: MissionStatus
    assigned_drone_id: Optional[int] = None
    pilot_id: int
    created_at: datetime
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    report_data: Optional[Dict[str, Any]] = None

class MissionStart(BaseModel):
    drone_id: int

class MissionComplete(BaseModel):
    report: Dict[str, Any]

class MissionAssign(BaseModel):
    drone_id: int