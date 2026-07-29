from fastapi import APIRouter, Depends, UploadFile, File
from app.ingestion.pipeline import pipeline
from app.auth import get_api_key
import shutil
import os

router = APIRouter()

@router.post("/documents")
async def upload_document(file: UploadFile = File(...), api_key: str = Depends(get_api_key)):
    temp_path = f"data/temp_{file.filename}"
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    count = await pipeline.ingest_file(temp_path)
    os.remove(temp_path)
    
    return {"message": f"Successfully ingested {count} chunks", "filename": file.filename}
