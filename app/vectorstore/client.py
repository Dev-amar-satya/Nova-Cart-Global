import chromadb
from chromadb.utils import embedding_functions
from app.config import settings
import os

class VectorStoreClient:
    def __init__(self):
        self.client = chromadb.PersistentClient(path=settings.VECTOR_DB_PATH)
        self.openai_ef = embedding_functions.OpenAIEmbeddingFunction(
            api_key=settings.OPENAI_API_KEY,
            model_name=settings.EMBEDDING_MODEL
        )
        self.collection = self.client.get_or_create_collection(
            name="novacart_docs",
            embedding_function=self.openai_ef
        )

    def add_documents(self, documents, metadatas, ids):
        self.collection.add(
            documents=documents,
            metadatas=metadatas,
            ids=ids
        )

    def query(self, query_texts, n_results=5, where=None):
        return self.collection.query(
            query_texts=query_texts,
            n_results=n_results,
            where=where
        )

    def get_count(self):
        return self.collection.count()

vector_store = VectorStoreClient()
