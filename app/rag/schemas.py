from pydantic import BaseModel
from typing import List, Dict, Any


class AskRequest(BaseModel):
    question: str
    top_k: int = 3


class RetrievedChunk(BaseModel):
    text: str
    score: float
    source: str


class AskResponse(BaseModel):
    answer: str
    retrieved_chunks: List[RetrievedChunk]
    latency_seconds: float
    evaluation: Dict[str, Any]