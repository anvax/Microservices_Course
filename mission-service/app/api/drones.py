from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from app.core.database import get_db
from app.core.dependencies import get_current_user, require_role
from app.schemas.drone import DroneCreate, DroneResponse, DroneUpdateStatus
from app.services.drone_service import DroneService

router = APIRouter()

@router.post("/", response_model=DroneResponse, status_code=201)
def create_drone(
    drone_data: DroneCreate,
    current_user = Depends(require_role(["engineer", "admin"])),
    db: Session = Depends(get_db)
):
    """Create a new drone (engineer/admin only)"""
    drone = DroneService.create_drone(db, drone_data)
    return drone

@router.get("/", response_model=List[DroneResponse])
def get_drones(
    status: Optional[str] = Query(None, description="Filter by status"),
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get list of all drones (authenticated users)"""
    drones = DroneService.get_drones(db, status)
    return drones

@router.get("/{drone_id}", response_model=DroneResponse)
def get_drone(
    drone_id: int,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get drone details by ID"""
    drone = DroneService.get_drone(db, drone_id)
    return drone

@router.patch("/{drone_id}/status", response_model=DroneResponse)
def update_drone_status(
    drone_id: int,
    status_data: DroneUpdateStatus,
    current_user = Depends(require_role(["engineer", "admin"])),
    db: Session = Depends(get_db)
):
    """Update drone status (engineer/admin only)"""
    drone = DroneService.update_drone_status(db, drone_id, status_data)
    return drone

@router.delete("/{drone_id}", status_code=204)
def delete_drone(
    drone_id: int,
    current_user = Depends(require_role(["admin"])),
    db: Session = Depends(get_db)
):
    """Delete a drone (admin only)"""
    DroneService.delete_drone(db, drone_id)
    return None