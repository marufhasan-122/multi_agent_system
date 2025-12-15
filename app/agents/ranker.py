# app/agents/ranker.py
class RankerAgent:
    def rank(self, documents: list, query: str):
        query_lower = query.lower()
        ranked_docs = sorted(
            documents,
            key=lambda doc: doc.lower().count(query_lower),
            reverse=True
        )
        return ranked_docs