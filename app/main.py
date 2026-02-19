from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging
from config.settings import get_settings
from app.routes import whatsapp_routes
from app.services.scheduler import scheduler_service

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
settings = get_settings()
app = FastAPI(
    title=settings.app_name,
    description="WhatsApp Learning Bot for Agentic AI Curriculum",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routes
app.include_router(whatsapp_routes.router)


@app.on_event("startup")
async def startup_event():
    """Initialize on startup"""
    logger.info(f"Starting {settings.app_name}")
    try:
        # Start the scheduler for automated messages
        scheduler_service.start()
        logger.info("Scheduler initialized successfully")
    except Exception as e:
        logger.warning(f"Could not initialize scheduler: {str(e)}")


@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown"""
    logger.info(f"Shutting down {settings.app_name}")
    try:
        scheduler_service.stop()
        logger.info("Scheduler stopped")
    except Exception as e:
        logger.warning(f"Error stopping scheduler: {str(e)}")


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to AgenticAscent",
        "description": "WhatsApp Learning Bot for Agentic AI",
        "version": "1.0.0",
        "endpoints": {
            "webhook": "/api/v1/webhook/whatsapp",
            "health": "/api/v1/health",
            "users": "/api/v1/users/{phone_number}",
            "progress": "/api/v1/users/{user_id}/progress",
            "stats": "/api/v1/stats"
        }
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app,
        host=settings.host,
        port=settings.port,
        log_level="info"
    )
