from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from app.core.database import get_db
from app.core.dependencies import get_current_user, require_role
from app.schemas.mission import MissionCreate, MissionResponse, MissionStart, MissionComplete
from app.services.mission_service import MissionService

router = APIRouter()

@router.post("/", response_model=MissionResponse, status_code=201)
def create_mission(
    mission_data: MissionCreate,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Create a new mission (requires authentication)"""
    mission = MissionService.create_mission(db, mission_data, current_user["user_id"])
    return mission

@router.get("/", response_model=List[MissionResponse])
def get_missions(
    status: Optional[str] = Query(None, description="Filter by status (pending, active, completed, cancelled)"),
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get list of missions (all users can view)"""
    missions = MissionService.get_missions(db, status_filter=status)
    return missions

@router.get("/{mission_id}", response_model=MissionResponse)
def get_mission(
    mission_id: int,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get mission details by ID"""
    mission = MissionService.get_mission(db, mission_id)
    return mission

@router.post("/{mission_id}/start", response_model=MissionResponse)
def start_mission(
    mission_id: int,
    start_data: MissionStart,
    current_user = Depends(require_role(["pilot", "engineer", "admin"])),
    db: Session = Depends(get_db)
):
    """Start a mission (requires pilot/engineer/admin role)"""
    mission = MissionService.start_mission(
        db, mission_id, start_data.drone_id, current_user["role"]
    )
    return mission

@router.post("/{mission_id}/complete", response_model=MissionResponse)
def complete_mission(
    mission_id: int,
    complete_data: MissionComplete,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Complete a mission and generate inspection report"""
    mission = MissionService.complete_mission(
        db, mission_id, complete_data, current_user["role"], current_user["user_id"]
    )
    return mission

@router.post("/{mission_id}/cancel", response_model=MissionResponse)
def cancel_mission(
    mission_id: int,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Cancel a mission (pilot who created it, engineer, or admin)"""
    mission = MissionService.cancel_mission(
        db, mission_id, current_user["role"], current_user["user_id"]
    )
    return mission

@router.get("/{mission_id}/report")
def get_mission_report(
    mission_id: int,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get the inspection report for a completed mission"""
    mission = MissionService.get_mission(db, mission_id)
    
    if mission.status != "completed":
        raise HTTPException(
            status_code=400,
            detail="Report only available for completed missions"
        )
    
    return mission.report_data