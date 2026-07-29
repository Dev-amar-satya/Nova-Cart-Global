from fastapi import APIRouter, Depends
from app.schema import QueryRequest, QueryResponse
from app.reasoning.agent import nova_agent
from app.auth import get_api_key

router = APIRouter()

@router.post("/query", response_model=QueryResponse)
async def query_intelligence(request: QueryRequest, api_key: str = Depends(get_api_key)):
    result = await nova_agent.run(request.query)
    return QueryResponse(
        answer=result["answer"],
        citations=result["citations"],
        reasoning_steps=result["reasoning_steps"],
        confidence_flag=not result["uncertainty_detected"]
    )
