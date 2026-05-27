from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from typing import List
from app.models.drone import Drone, DroneStatus
from app.schemas.drone import DroneCreate, DroneUpdateStatus

class DroneService:
    
    @staticmethod
    def create_drone(db: Session, drone_data: DroneCreate) -> Drone:
        """Create a new drone"""
        db_drone = Drone(
            name=drone_data.name,
            model=drone_data.model,
            status=DroneStatus.AVAILABLE,
            battery_level=100.0
        )
        db.add(db_drone)
        db.commit()
        db.refresh(db_drone)
        return db_drone
    
    @staticmethod
    def get_drone(db: Session, drone_id: int) -> Drone:
        """Get drone by ID"""
        drone = db.query(Drone).filter(Drone.id == drone_id).first()
        if not drone:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Drone not found"
            )
        return drone
    
    @staticmethod
    def get_drones(db: Session, status_filter: str = None) -> List[Drone]:
        """Get all drones with optional status filter"""
        query = db.query(Drone)
        
        if status_filter:
            query = query.filter(Drone.status == status_filter)
        
        return query.all()
    
    @staticmethod
    def update_drone_status(db: Session, drone_id: int, status_data: DroneUpdateStatus) -> Drone:
        """Update drone status"""
        drone = DroneService.get_drone(db, drone_id)
        
        drone.status = status_data.status
        
        if status_data.battery_level is not None:
            drone.battery_level = status_data.battery_level
        
        db.commit()
        db.refresh(drone)
        
        return drone
    
    @staticmethod
    def delete_drone(db: Session, drone_id: int) -> None:
        """Delete a drone"""
        drone = DroneService.get_drone(db, drone_id)
        db.delete(drone)
        db.commit()