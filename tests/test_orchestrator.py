# tests/test_orchestrator.py
from app.agents.orchestrator import OrchestratorAgent

def test_orchestrator_process():
    orchestrator = OrchestratorAgent("data/docs.txt")
    result = orchestrator.process("FastAPI")

    assert "summary" in result
    assert "formatted_answer" in result
    assert "extracted_info" in result
    assert len(result["ranked_items"]) > 0
    assert "agents_used" in result["metadata"]
    assert "Ranker" in result["metadata"]["agents_used"]
    assert "Extractor" in result["metadata"]["agents_used"]
