import pytest
from app.ingestion.loader import loader
from app.ingestion.chunker import chunker
from pathlib import Path

def test_loader_json():
    path = Path("data/orders.json")
    docs = loader.load(path)
    assert len(docs) > 0
    assert "content" in docs[0]
    assert docs[0]["metadata"]["source"] == "orders.json"

def test_chunker_metadata():
    docs = [{"content": "This is a test order for SKU X88", "metadata": {"source": "orders.json"}}]
    chunks = chunker.chunk(docs)
    assert len(chunks) > 0
    assert chunks[0]["metadata"]["department"] == "sales"
    assert "chunk_id" in chunks[0]["metadata"]
