from typing import List, Dict, Any
import uuid

class MetadataAwareChunker:
    def __init__(self, chunk_size: int = 500, chunk_overlap: int = 50):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def chunk(self, documents: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        chunked_docs = []
        for doc in documents:
            content = doc["content"]
            base_metadata = doc["metadata"]
            
            # Simplified chunking for demonstration
            # In production, use LangChain's RecursiveCharacterTextSplitter
            words = content.split()
            for i in range(0, len(words), self.chunk_size - self.chunk_overlap):
                chunk_text = " ".join(words[i:i + self.chunk_size])
                chunk_metadata = base_metadata.copy()
                chunk_metadata["chunk_id"] = str(uuid.uuid4())
                
                # Infer department/domain from filename
                source = chunk_metadata["source"].lower()
                if "order" in source:
                    chunk_metadata["department"] = "sales"
                elif "ticket" in source or "refund" in source:
                    chunk_metadata["department"] = "support"
                elif "warehouse" in source or "logistics" in source:
                    chunk_metadata["department"] = "logistics"
                elif "contract" in source:
                    chunk_metadata["department"] = "legal"
                else:
                    chunk_metadata["department"] = "general"

                chunked_docs.append({
                    "content": chunk_text,
                    "metadata": chunk_metadata,
                    "id": chunk_metadata["chunk_id"]
                })
        return chunked_docs

chunker = MetadataAwareChunker()
