# app/schemas.py
from pydantic import BaseModel

class QueryRequest(BaseModel):
    query: str

class QueryResponse(BaseModel):
    query: str
    ranked_items: list
    extracted_info: list
    summary: str
    formatted_answer: str
    metadata: dict