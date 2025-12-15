# app/api.py
from fastapi import APIRouter
from app.schemas import QueryRequest, QueryResponse  
from app.agents.orchestrator import OrchestratorAgent

router = APIRouter()
orchestrator = OrchestratorAgent("data/docs.txt")

@router.get("/")
def root():
    return {
        "message": "Multi-Agent System API",
        "version": "2.0.0", 
        "endpoints": {
            "health": "/health",
            "query": "/query",
            "docs": "/docs"
        }
    }

@router.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "multi-agent-system",
        "version": "2.0.0",  
        "agents": ["Retriever", "Ranker", "Extractor", "Summarizer", "Responder", "Orchestrator"]
    }


@router.post("/query", response_model=QueryResponse)
def query_agent(request: QueryRequest):
    return orchestrator.process(request.query)