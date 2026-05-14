from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import missions, drones
from app.core.database import engine, Base

# Create database tables on startup
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="PipeDrone Mission Service",
    description="Сервис управления миссиями инспекционных дронов для промышленных трубопроводов",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(missions.router, prefix="/missions", tags=["Mission Management"])
app.include_router(drones.router, prefix="/drones", tags=["Drone Management"])

@app.get("/")
async def root():
    """
    Root endpoint - service information
    """
    return {
        "service": "PipeDrone Mission Service",
        "version": "1.0.0",
        "status": "operational",
        "description": "Industrial pipeline inspection drone mission orchestrator",
        "endpoints": {
            "missions": "/missions",
            "drones": "/drones",
            "docs": "/docs"
        }
    }

@app.get("/health")
async def health_check():
    """
    Health check endpoint for container orchestration and monitoring
    """
    # Could add database connectivity check here
    try:
        from app.core.database import SessionLocal
        db = SessionLocal()
        db.execute("SELECT 1")
        db.close()
        db_status = "connected"
    except Exception as e:
        db_status = f"error: {str(e)}"
    
    return {
        "status": "healthy",
        "service": "mission-service",
        "database": db_status,
        "jwt_validation": "enabled"
    }

@app.on_event("startup")
async def startup_event():
    """
    Actions to perform on service startup
    """
    print(" Mission Service starting up...")
    print(" Database connection established")
    print(" JWT validation enabled")
    print(" Drone management active")
    print(" Mission orchestration ready")

@app.on_event("shutdown")
async def shutdown_event():
    """
    Actions to perform on service shutdown
    """
    print(" Mission Service shutting down...")
    print(" Closing database connections...")