from sqlalchemy.orm import Session
from sqlalchemy import and_
from fastapi import HTTPException, status
from datetime import datetime
from typing import List, Optional
from app.models.mission import Mission, MissionStatus
from app.models.drone import Drone, DroneStatus
from app.schemas.mission import MissionCreate, MissionComplete
from app.services.defect_generator import DefectGenerator

class MissionService:
    
    @staticmethod
    def create_mission(db: Session, mission_data: MissionCreate, pilot_id: int) -> Mission:
        """Create a new mission"""
        db_mission = Mission(
            title=mission_data.title,
            description=mission_data.description,
            coordinates=mission_data.coordinates,
            duration_minutes=mission_data.duration_minutes,
            pilot_id=pilot_id,
            status=MissionStatus.PENDING
        )
        db.add(db_mission)
        db.commit()
        db.refresh(db_mission)
        return db_mission
    
    @staticmethod
    def get_mission(db: Session, mission_id: int) -> Mission:
        """Get mission by ID"""
        mission = db.query(Mission).filter(Mission.id == mission_id).first()
        if not mission:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Mission not found"
            )
        return mission
    
    @staticmethod
    def get_missions(db: Session, pilot_id: Optional[int] = None, status_filter: Optional[str] = None) -> List[Mission]:
        """Get missions with optional filters"""
        query = db.query(Mission)
        
        if pilot_id:
            query = query.filter(Mission.pilot_id == pilot_id)
        
        if status_filter:
            query = query.filter(Mission.status == status_filter)
        
        return query.order_by(Mission.created_at.desc()).all()
    
    @staticmethod
    def start_mission(db: Session, mission_id: int, drone_id: int, pilot_role: str) -> Mission:
        """Start a mission (requires pilot or engineer role)"""
        if pilot_role not in ["pilot", "engineer", "admin"]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Only pilots or engineers can start missions"
            )
        
        mission = MissionService.get_mission(db, mission_id)
        
        if mission.status != MissionStatus.PENDING:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Mission cannot be started. Current status: {mission.status}"
            )
        
        # Check drone availability
        drone = db.query(Drone).filter(Drone.id == drone_id).first()
        if not drone:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Drone not found"
            )
        
        if drone.status != DroneStatus.AVAILABLE:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Drone is not available. Current status: {drone.status}"
            )
        
        # Update mission
        mission.status = MissionStatus.ACTIVE
        mission.assigned_drone_id = drone_id
        mission.started_at = datetime.utcnow()
        
        # Update drone
        drone.status = DroneStatus.FLYING
        drone.battery_level -= 10  # Simulate battery drain
        
        db.commit()
        db.refresh(mission)
        
        return mission
    
    @staticmethod
    def complete_mission(db: Session, mission_id: int, complete_data: MissionComplete, user_role: str, user_id: int) -> Mission:
        """Complete a mission and generate report"""
        mission = MissionService.get_mission(db, mission_id)
        
        if mission.status != MissionStatus.ACTIVE:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Mission cannot be completed. Current status: {mission.status}"
            )
        
        # Check if user is the pilot who created the mission or an admin
        if mission.pilot_id != user_id and user_role != "admin":
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Only the mission pilot or admin can complete this mission"
            )
        
        # Generate defect report if not provided
        if not complete_data.report:
            report = DefectGenerator.generate_report(mission.duration_minutes)
        else:
            report = complete_data.report
        
        # Update mission
        mission.status = MissionStatus.COMPLETED
        mission.completed_at = datetime.utcnow()
        mission.report_data = report
        
        # Update drone back to available
        if mission.assigned_drone_id:
            drone = db.query(Drone).filter(Drone.id == mission.assigned_drone_id).first()
            if drone:
                drone.status = DroneStatus.AVAILABLE
                drone.battery_level = report.get("inspection_summary", {}).get("battery_end_percent", drone.battery_level)
        
        db.commit()
        db.refresh(mission)
        
        return mission
    
    @staticmethod
    def cancel_mission(db: Session, mission_id: int, user_role: str, user_id: int) -> Mission:
        """Cancel a mission"""
        mission = MissionService.get_mission(db, mission_id)
        
        if mission.status not in [MissionStatus.PENDING, MissionStatus.ACTIVE]:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Cannot cancel mission with status: {mission.status}"
            )
        
        # Check permissions
        if mission.pilot_id != user_id and user_role not in ["engineer", "admin"]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You don't have permission to cancel this mission"
            )
        
        # Update mission
        mission.status = MissionStatus.CANCELLED
        
        # Free up drone if it was assigned
        if mission.assigned_drone_id and mission.status == MissionStatus.ACTIVE:
            drone = db.query(Drone).filter(Drone.id == mission.assigned_drone_id).first()
            if drone:
                drone.status = DroneStatus.AVAILABLE
        
        db.commit()
        db.refresh(mission)
        
        return mission