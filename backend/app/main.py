from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import router
from app.config import settings
from app.utils.logger import logger

# Create FastAPI app
app = FastAPI(
    title="MCP Smart Productivity Agent",
    description="AI-powered multi-agent system for assignment generation",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routes
app.include_router(router, prefix="/api", tags=["main"])

@app.on_event("startup")
async def startup_event():
    """Initialize on startup"""
    logger.info("Starting MCP Smart Productivity Agent")
    logger.info(f"Upload directory: {settings.upload_dir}")
    logger.info(f"Generated directory: {settings.generated_dir}")
    logger.info(f"ChromaDB directory: {settings.chroma_db_dir}")

@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown"""
    logger.info("Shutting down MCP Smart Productivity Agent")

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "MCP Smart Productivity Agent API",
        "version": "1.0.0",
        "docs": "/docs"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
