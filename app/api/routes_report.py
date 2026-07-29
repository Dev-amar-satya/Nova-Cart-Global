from fastapi import APIRouter, Depends
from app.schema import QueryRequest
from app.reasoning.agent import nova_agent
from app.auth import get_api_key

router = APIRouter()

@router.post("/reports")
async def generate_report(request: QueryRequest, api_key: str = Depends(get_api_key)):
    # Reuses the agent for high-level synthesis
    prompt = f"Generate an executive brief report for: {request.query}. Use Markdown format."
    result = await nova_agent.run(prompt)
    return {"report": result["answer"], "citations": result["citations"]}
