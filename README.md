# NovaCart AI Intelligence

NovaCart AI Intelligence is a production-ready RAG (Retrieval-Augmented Generation) system designed for multi-hop reasoning across enterprise data silos.

## 🚀 Key Features
- **Multi-Hop Reasoning:** Powered by LangGraph for deterministic, state-driven agent logic.
- **Metadata-Aware Chunking:** Every chunk is contextualized with source, department, and version.
- **Strict Citations:** Every claim is backed by source metadata to ensure auditability.
- **Uncertainty Guardrails:** Automatic detection of conflicting or missing information.
- **Modular Architecture:** Clean separation of concerns between ingestion, storage, reasoning, and API.

## 🏗️ Architecture
The system consists of:
1. **FastAPI Layer:** RESTful endpoints for queries, document ingestion, and health checks.
2. **Ingestion Pipeline:** Asynchronous pipeline for loading and chunking diverse data formats (JSON, CSV, MD, TXT).
3. **Vector Store:** ChromaDB for persistent semantic search.
4. **Reasoning Agent:** A LangGraph agent that uses tools to search across domains (Sales, Support, Logistics, Legal).

## 🛠️ Setup

### Prerequisites
- Python 3.11+
- OpenAI API Key
- Docker (optional)

### Local Setup
1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create a `.env` file based on `.env.example` and add your `OPENAI_API_KEY`.
4. Run the application:
   ```bash
   python -m app.main
   ```

### Docker Setup
1. Build and run with Docker Compose:
   ```bash
   docker-compose up --build
   ```

## 📖 API Usage

### Query Intelligence
`POST /api/v1/query`
```json
{
  "query": "Why did refund requests spike for Berlin orders in February, and which supplier is responsible?"
}
```

### Health Check
`GET /health`

## 🧪 Testing
Run tests using pytest:
```bash
pytest tests/
```

## 📄 Design Decisions
For a detailed look at the architectural choices, see [DESIGN_DECISIONS.md](./DESIGN_DECISIONS.md).
# Nova-Cart-Global
