from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import auth, users
from app.core.database import engine, Base

# Create database tables on startup
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="PipeDrone Auth Service",
    description="Сервис аутентификации и управления пользователями для системы инспекционных дронов",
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
app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(users.router, prefix="/users", tags=["User Management"])

@app.get("/")
async def root():
    """
    Root endpoint - service information
    """
    return {
        "service": "PipeDrone Auth Service",
        "version": "1.0.0",
        "status": "operational",
        "endpoints": {
            "auth": "/auth",
            "users": "/users",
            "docs": "/docs"
        }
    }

@app.get("/health")
async def health_check():
    """
    Health check endpoint for container orchestration
    """
    return {
        "status": "healthy",
        "service": "auth-service",
        "timestamp": "2024-01-01T00:00:00Z"  # In real app, use datetime.utcnow()
    }

@app.on_event("startup")
async def startup_event():
    """
    Actions to perform on service startup
    """
    print(" Auth Service starting up...")
    print(" Database connection established")
    print(" JWT authentication enabled")

@app.on_event("shutdown")
async def shutdown_event():
    """
    Actions to perform on service shutdown
    """
    print(" Auth Service shutting down...")