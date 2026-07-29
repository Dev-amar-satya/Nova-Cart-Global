from pathlib import Path
from app.ingestion.loader import loader
from app.ingestion.chunker import chunker
from app.vectorstore.client import vector_store
from loguru import logger

class IngestionPipeline:
    async def ingest_directory(self, data_dir: str):
        path = Path(data_dir)
        for file_path in path.iterdir():
            if file_path.is_file():
                logger.info(f"Ingesting {file_path}")
                try:
                    docs = loader.load(file_path)
                    chunks = chunker.chunk(docs)
                    
                    texts = [c["content"] for c in chunks]
                    metadatas = [c["metadata"] for c in chunks]
                    ids = [c["id"] for c in chunks]
                    
                    vector_store.add_documents(texts, metadatas, ids)
                    logger.success(f"Successfully ingested {len(chunks)} chunks from {file_path}")
                except Exception as e:
                    logger.error(f"Failed to ingest {file_path}: {e}")

    async def ingest_file(self, file_path: str):
        path = Path(file_path)
        logger.info(f"Ingesting {path}")
        docs = loader.load(path)
        chunks = chunker.chunk(docs)
        
        texts = [c["content"] for c in chunks]
        metadatas = [c["metadata"] for c in chunks]
        ids = [c["id"] for c in chunks]
        
        vector_store.add_documents(texts, metadatas, ids)
        return len(chunks)

pipeline = IngestionPipeline()
