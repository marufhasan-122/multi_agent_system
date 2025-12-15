# app/agents/extractor.py
import re

class ExtractorAgent:
    def extract(self, documents: list):
        extracted_keywords = set()
        for doc in documents:
            keywords = re.findall(r'\b[A-Z][a-z]+\b', doc)
            extracted_keywords.update(keywords)
        
        return list(extracted_keywords)