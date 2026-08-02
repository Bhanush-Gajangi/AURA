from fastapi import FastAPI

from backend.config.settings import settings

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
)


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