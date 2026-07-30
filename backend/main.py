from fastapi import FastAPI

app = FastAPI(
    title="AURA API",
    version="0.1.0"
)

@app.get("/")
async def root():
    return {
        "project": "AURA",
        "status": "Running"
    }

@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }# FastAPI application entry point for AURA.