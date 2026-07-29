from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class QueryRequest(BaseModel):
    query: str = Field(..., example="Why did refund requests spike for Berlin orders in February?")
    filters: Optional[Dict[str, Any]] = None

class QueryResponse(BaseModel):
    answer: str
    citations: List[Dict[str, Any]]
    reasoning_steps: List[Any]
    confidence_flag: bool

class DocumentRequest(BaseModel):
    content: str
    metadata: Dict[str, Any]

class HealthResponse(BaseModel):
    status: str
    vector_count: int
    model: str
