from fastapi import FastAPI
from fastapi.responses import JSONResponse
import os

app = FastAPI(title="Dogfood FastAPI AI Agent", version="1.0.0")

@app.get("/")
async def root():
    return {"message": "FastAPI AI Agent running", "status": "healthy"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

@app.get("/api/agent")
async def agent_info():
    return {
        "name": "dogfood-ai-agent",
        "capabilities": ["text-generation", "vector-search"],
        "vector_db": "pgvector",
        "status": "ready"
    }
