from fastapi import FastAPI

from backend.config.settings import settings
from backend.routers.story import router as story_router

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
)

app.include_router(story_router)


@app.get("/")
async def root():
    return {
        "project": settings.PROJECT_NAME,
        "version": settings.VERSION,
        "status": "Running 🚀",
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy",
    }