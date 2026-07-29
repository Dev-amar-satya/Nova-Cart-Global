from typing import List, Optional, Dict, Any
from langchain.tools import tool
from app.vectorstore.client import vector_store
from loguru import logger

@tool
def search_documents(query: str, department: Optional[str] = None, source: Optional[str] = None) -> List[Dict[str, Any]]:
    """
    Search NovaCart Global documents using semantic search.
    Optional filters:
    - department: 'sales', 'support', 'logistics', 'legal'
    - source: specific filename like 'orders.json'
    """
    logger.info(f"Tool called: search_documents(query='{query}', department={department}, source={source})")
    
    where = {}
    if department:
        where["department"] = department
    if source:
        where["source"] = source
    
    if not where:
        where = None
        
    results = vector_store.query(query_texts=[query], n_results=5, where=where)
    
    formatted_results = []
    for i in range(len(results["documents"][0])):
        formatted_results.append({
            "content": results["documents"][0][i],
            "metadata": results["metadatas"][0][i]
        })
    return formatted_results

tools = [search_documents]
