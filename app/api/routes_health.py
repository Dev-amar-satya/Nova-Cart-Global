from fastapi import APIRouter
from app.schema import HealthResponse
from app.vectorstore.client import vector_store
from app.config import settings

router = APIRouter()

@router.get("/health", response_model=HealthResponse)
async def health_check():
    return HealthResponse(
        status="healthy",
        vector_count=vector_store.get_count(),
        model=settings.MODEL_NAME
    )
