# NovaCart AI Intelligence - Design Decisions

## 1. Architecture Overview
The system follows a modular micro-slice architecture, separating concerns between ingestion, storage, reasoning, and delivery (API).

- **API Layer (FastAPI):** Chosen for its performance, asynchronous support, and automatic OpenAPI documentation.
- **Ingestion Pipeline:** Metadata-aware chunking ensures that every piece of information is contextualized with its source, department, and version.
- **Vector Store (ChromaDB):** Used as a local, lightweight vector database for semantic search. It's easily swappable with Qdrant or Pinecone.
- **Reasoning Layer (LangGraph):** Employs a state-machine approach for multi-hop reasoning. This provides more control and determinism compared to simple ReAct agents.
- **Citation Engine:** A post-processing step that ensures every claim is backed by source metadata retrieved from the vector store.

## 2. Decision Log

### 2.1 Multi-Hop Reasoning via LangGraph
Instead of a single LLM call, we use LangGraph to orchestrate a sequence of tool calls. This allows the agent to:
1. Identify the need for specific data (e.g., SKUs from support tickets).
2. Use that data to filter subsequent searches (e.g., warehouse logs for that SKU).
3. Synthesize a final answer with cross-domain insights.

### 2.2 Metadata-Aware Chunking
Chunks are not just text; they carry `source`, `version`, and `department`. This is critical for:
- Filtering results to avoid "semantic noise" from irrelevant departments.
- Handling version conflicts (e.g., Policy v1 vs v2) by preferring newer timestamps or explicit versioning.

### 2.3 Strict Citations
Every claim is mapped back to its `doc_id` and `metadata`. This addresses the enterprise requirement for auditability and trust.

### 2.4 Uncertainty Guardrails
The agent is prompted to identify "Uncertainty Flags" when data is missing or contradictory. This prevents hallucinations in high-stakes enterprise scenarios.
