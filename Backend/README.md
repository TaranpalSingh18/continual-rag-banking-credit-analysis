# Backend - RAG Credit Analysis Pipeline

FastAPI backend for the Continual RAG Agent. This service handles:
- Document ingestion with conflict detection
- FAISS vector indexing (active + archive)
- Dual-path retrieval
- LLM-powered credit analysis with memory
- Retention testing for catastrophic forgetting
- Drift monitoring for output quality

## Setup

### 1. Virtual Environment
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment
Create or update `.env`:
```env
GROQ_API_KEY=your_api_key_here
DATABASE_URL=sqlite:///./credit_analysis.db
FAISS_INDEX_PATH=./data/faiss_index
ARCHIVE_INDEX_PATH=./data/archive_index
```

### 4. Run Server
```bash
python main.py
```

API will be at http://localhost:8000

## Project Structure

- `src/api/` - FastAPI routes and pipeline orchestration
- `src/agents/` - LangChain credit analysis agent with memory
- `src/config/` - Settings and configuration
- `src/conflict_detection/` - Conflict detector
- `src/data_sources/` - External API integration
- `src/evaluation/` - Retention tester and drift monitor
- `src/indexing/` - Incremental FAISS indexer
- `src/ingestion/` - Metadata tagger
- `src/retrieval/` - Dual-path retriever
- `src/utils/` - Logger and utilities

## API Documentation

Visit http://localhost:8000/docs for interactive Swagger documentation.

## Key Endpoints

- `POST /api/ingest` - Ingest documents
- `POST /api/analyze-credit` - Analyze credit
- `GET /api/memory/recall` - Recall memories
- `GET /api/evaluate/retention` - Retention testing
- `GET /api/evaluate/drift` - Drift monitoring
- `GET /api/health` - Health check
