# app/agents/orchestrator.py
import time
from app.agents.retriever import RetrieverAgent
from app.agents.ranker import RankerAgent
from app.agents.extractor import ExtractorAgent
from app.agents.summarizer import SummarizerAgent
from app.agents.responder import ResponderAgent

class OrchestratorAgent:
    def __init__(self, data_path: str):
        self.retriever = RetrieverAgent(data_path)
        self.ranker = RankerAgent()
        self.extractor = ExtractorAgent()
        self.summarizer = SummarizerAgent()
        self.responder = ResponderAgent()

    def process(self, query: str):
        start_time = time.time()
        retrieved_docs = self.retriever.retrieve(query)
        ranked_docs = self.ranker.rank(retrieved_docs, query)
        extracted_info = self.extractor.extract(ranked_docs)
        summary = self.summarizer.summarize(ranked_docs)
        final_answer = self.responder.respond(query, summary, extracted_info)

        end_time = time.time()

        return {
            "query": query,
            "ranked_items": ranked_docs,
            "extracted_info": extracted_info,
            "summary": summary,
            "formatted_answer": final_answer,
            "metadata": {
                "agents_used": ["Retriever", "Ranker", "Extractor", "Summarizer", "Responder", "Orchestrator"],
                "processing_time_ms": int((end_time - start_time) * 1000)
            }
        }