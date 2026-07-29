from fastapi import FastAPI
from app.config import settings
from app.api import routes_query, routes_documents, routes_health, routes_report
from app.ingestion.pipeline import pipeline
from loguru import logger
import uvicorn

app = FastAPI(
    title=settings.PROJECT_NAME,
    version="1.0.0",
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# Routes
app.include_router(routes_health.router, tags=["Health"])
app.include_router(routes_query.router, prefix=settings.API_V1_STR, tags=["Query"])
app.include_router(routes_documents.router, prefix=settings.API_V1_STR, tags=["Ingestion"])
app.include_router(routes_report.router, prefix=settings.API_V1_STR, tags=["Reporting"])

@app.on_event("startup")
async def startup_event():
    logger.info("Starting up NovaCart AI Intelligence...")
    # Initial data ingestion
    await pipeline.ingest_directory("data")
    logger.info("Initial ingestion complete.")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
