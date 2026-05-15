from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
import logging
from app.config import settings
from app.middleware.rate_limiter import RateLimiterMiddleware
from app.database.session import engine, Base

# Setup logging
logging.basicConfig(
    level=settings.LOG_LEVEL,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    logger.info("✅ Database initialized")
    yield
    # Shutdown
    await engine.dispose()
    logger.info("🛑 Database connection closed")

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION,
    description="Advanced AI-powered document summarization platform",
    lifespan=lifespan
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS.split(","),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Rate Limiting Middleware
app.add_middleware(RateLimiterMiddleware)

# Routes
from app.routes import documents, summarize, legal

app.include_router(documents.router, prefix="/api/documents", tags=["documents"])
app.include_router(summarize.router, prefix="/api/summarize", tags=["summarize"])
app.include_router(legal.router, prefix="/api/legal", tags=["legal"])

@app.get("/health")
async def health_check():
    return {"status": "healthy", "version": settings.VERSION}

@app.get("/")
async def root():
    return {
        "message": "AI Document Summarizer API",
        "version": settings.VERSION,
        "docs": "/docs"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
