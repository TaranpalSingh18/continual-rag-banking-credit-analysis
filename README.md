# Continual RAG — Banking Credit Analysis

This repository contains a full-stack continual RAG (Retrieval-Augmented Generation) system for banking credit analysis.

Overview
- Backend: FastAPI + Groq LLM integration, MongoDB for metadata, FAISS for vector indexing.
- Frontend: React + Vite single-page app (dark premium dashboard)
- Ingestion: Conflict-aware incremental indexing pipeline with dual-path retrieval (active + archive indexes)

Frontend screenshots
The repository expects screenshots under `docs/screenshots/`. Add images named:

- `docs/screenshots/frontend-1.png` — Main dashboard view
- `docs/screenshots/frontend-2.png` — Query / analysis view
- `docs/screenshots/frontend-3.png` — Drift / retention monitor


Example markdown to include a screenshot:

![Dashboard](docs/screenshots/frontend-1.png)

Inline preview image (small placeholder):

![Preview](data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8Xw8AAnsB9U8f2p8AAAAASUVORK5CYII=)

How to run (development)

Backend
1. Create a Python virtualenv and install dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r Backend/requirements.txt
```

2. Start the backend:

```powershell
cd Backend
uvicorn main:app --reload --port 8000
```

Frontend

```bash
cd Frontend
npm install
npm run dev
```

Notes
- Add real frontend screenshots to `docs/screenshots/` before pushing to GitHub to show UI work.
- Sensitive files like `.env` are ignored by `.gitignore`.

License
MIT
# 🏦 Continual RAG Agent for Banking Credit Analysis

A production-grade LLM-powered agent that continuously ingests regulatory, financial, and market data to deliver conflict-resolved, source-cited credit assessments without forgetting the past.

## 📋 Project Structure

```
agentic_ai/
├── Backend/
│   ├── src/
│   │   ├── api/              # FastAPI routes and pipeline
│   │   ├── agents/           # LangChain credit analysis agent with memory
│   │   ├── config/           # Settings and configuration
│   │   ├── conflict_detection/  # Conflict detector module
│   │   ├── data_sources/     # External API fetchers (RBI, SEBI, NSE, etc.)
│   │   ├── evaluation/       # Retention tester & drift monitor
│   │   ├── indexing/         # Incremental FAISS indexer
│   │   ├── ingestion/        # Metadata tagger
│   │   ├── retrieval/        # Dual-path retriever
│   │   └── utils/            # Logger and utilities
│   ├── main.py               # FastAPI entry point
│   ├── requirements.txt       # Python dependencies
│   ├── .env                  # Environment variables
│   └── .gitignore
│
├── Frontend/
│   ├── src/
│   │   ├── components/       # Reusable React components
│   │   ├── pages/            # Page components
│   │   ├── services/         # API client service
│   │   ├── styles/           # CSS stylesheets
│   │   ├── App.jsx          # Main app component
│   │   └── main.jsx         # React entry point
│   ├── public/               # Static assets
│   ├── vite.config.js        # Vite configuration
│   ├── package.json          # Node dependencies
│   ├── tsconfig.json         # TypeScript config
│   └── .gitignore
│
└── agentci_ai.pptx           # Original architecture presentation

```

## 🏗️ System Architecture

### Core Components

1. **Data Sources** (`data_sources/fetcher.py`)
   - Fetch regulatory updates (RBI, SEBI circulars)
   - Customer financial data
   - Market reports (NSE, BSE)
   - External APIs integration

2. **Metadata Tagger** (`ingestion/metadata_tagger.py`)
   - Stamps chunks with source, date, version, domain
   - Auto-detects document domain
   - Prevents stale knowledge

3. **Conflict Detector** (`conflict_detection/detector.py`)
   - Identifies superseded rules
   - Detects contradictions between documents
   - Flags misleading citations

4. **Incremental Indexer** (`indexing/incremental_indexer.py`)
   - Indexes only changed chunks
   - Avoids full re-indexing
   - Manages active and archive indexes

5. **Dual-Path Retriever** (`retrieval/dual_path_retriever.py`)
   - Searches current (active) index
   - Searches historical (archive) index
   - Enables temporal reasoning

6. **Credit Analysis Agent** (`agents/credit_agent.py`)
   - Built with LangChain + LangGraph
   - Powered by Groq API
   - Maintains memory to prevent forgetting
   - Generates grounded, cited analyses

7. **Retention Tester** (`evaluation/retention_tester.py`)
   - Detects catastrophic forgetting
   - Benchmarks agent memory consistency
   - Provides health checks

8. **Drift Monitor** (`evaluation/drift_monitor.py`)
   - Tracks output quality over time
   - Detects concept drift
   - Alerts on degradation

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- Node.js 18+
- Groq API Key (get it from https://console.groq.com/)

### Backend Setup

1. **Create virtual environment:**
```bash
cd Backend
python -m venv .venv
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
source .venv/bin/activate
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Configure environment:**
```bash
# Edit .env with your Groq API key
GROQ_API_KEY=your_key_here
```

4. **Start the backend server:**
```bash
python main.py
```

The API will be available at `http://localhost:8000`
- API docs: `http://localhost:8000/docs`
- Health check: `http://localhost:8000/api/health`

### Frontend Setup

1. **Install dependencies:**
```bash
cd Frontend
npm install
```

2. **Start development server:**
```bash
npm run dev
```

The frontend will be available at `http://localhost:3000`

## 📚 API Endpoints

### Credit Analysis
```bash
POST /api/analyze-credit
```
Analyze credit using RAG pipeline
```json
{
  "query": "Is customer eligible for 5M loan?",
  "customer_id": "CUST123",
  "domain": "credit"
}
```

### Document Ingestion
```bash
POST /api/ingest
```
Ingest and index documents with conflict detection
```json
{
  "documents": {
    "RBI_Circular_2024": "content...",
    "Customer_Financials": "content..."
  },
  "source_type": "regulatory"
}
```

### Memory Recall
```bash
GET /api/memory/recall?query=previous_query
```
Recall stored memories from agent

### Evaluation
```bash
GET /api/evaluate/retention
GET /api/evaluate/drift
```
Run retention tests and drift monitoring

### Health Check
```bash
GET /api/health
```

## 🎨 Frontend Features

### 1. Query Interface (`/`)
- Submit credit analysis queries
- View grounded, cited analyses
- Display component architecture
- System component cards

### 2. Drift Monitoring (`/drift`)
- Real-time drift detection
- Retention testing results
- Output quality metrics
- KL divergence tracking
- Alerts for degradation

### 3. Memory Viewer (`/memory`)
- Search agent memory
- View stored memories
- Memory statistics
- Forgetting detection status
- Memory health dashboard

## 🔧 Tech Stack

### Backend
- **Framework:** FastAPI
- **LLM Integration:** LangChain + LangGraph
- **LLM:** Groq API (Mixtral-8x7b)
- **Vector DB:** FAISS (CPU)
- **External APIs:** RBI, SEBI, NSE
- **Database:** SQLite
- **Async:** AsyncIO

### Frontend
- **Framework:** React 18
- **Build Tool:** Vite
- **HTTP Client:** Axios
- **Routing:** React Router
- **Charts:** Chart.js + react-chartjs-2
- **Styling:** CSS3

## 🧠 Key Features

### Continual Ingestion
- Continuous, conflict-aware document ingestion
- Incremental indexing (no full re-indexing)
- Metadata preservation (source, date, version, domain)

### Conflict Resolution
- Automatic superseding rule detection
- Contradiction identification
- Safe document decommissioning

### Dual-Path Retrieval
- Simultaneous current and historical searches
- Temporal reasoning capabilities
- Context ranking by recency and relevance

### Memory Management
- Agent conversation history
- Retention testing for memory integrity
- Prevention of catastrophic forgetting
- Memory recall and context preservation

### Continuous Evaluation
- **Retention Tester:** Benchmarks answer consistency
- **Drift Monitor:** Tracks output quality metrics
- **KL Divergence:** Statistical distribution analysis

## 📊 Evaluation Metrics

### Retention Testing
- **Consistency Score:** % match with baseline answers
- **Forgetting Events:** Count of forgotten answers
- **Answer Stability:** Consistency across time

### Drift Monitoring
- **KL Divergence:** Distribution shift detection
- **Confidence Scores:** Output confidence tracking
- **Citation Patterns:** Source reference patterns
- **Recommendation Distribution:** Approve/Reject/Review ratios

## 🔐 Environment Variables

```env
# Groq API
GROQ_API_KEY=your_key_here
GROQ_MODEL=mixtral-8x7b-32768

# Paths
FAISS_INDEX_PATH=./data/faiss_index
ARCHIVE_INDEX_PATH=./data/archive_index
METADATA_STORE_PATH=./data/metadata_store

# Configuration
CONFLICT_THRESHOLD=0.75
EMBEDDING_MODEL=all-MiniLM-L6-v2
LOG_LEVEL=INFO
DEBUG=False
```

## 📖 Development

### Running Tests
```bash
# Backend tests
cd Backend
pytest

# Frontend tests
cd Frontend
npm run test
```

### Building for Production

**Backend:**
```bash
# Create Docker image or deploy directly
python main.py
```

**Frontend:**
```bash
npm run build
# Deploy dist/ folder to static host
```

## 🤝 Architecture Flow

1. **Ingestion Phase**
   - External APIs fetch latest data
   - Metadata tagger enriches documents
   - Conflict detector identifies issues
   - Incremental indexer updates FAISS

2. **Query Phase**
   - Query processed and embedded
   - Dual-path retriever searches active + archive
   - Context re-ranker scores results
   - LLM generates grounded analysis

3. **Evaluation Phase**
   - Retention tester checks memory
   - Drift monitor tracks output quality
   - Alerts triggered if issues detected

4. **Memory Management**
   - Agent stores analysis in memory
   - Previous answers recalled for consistency
   - Forgetting detected and prevented

## 📝 Notes

- **First Run:** Initial FAISS index creation may take time
- **API Keys:** Ensure Groq API key is set in .env
- **External APIs:** Mock implementations provided; integrate actual endpoints as needed
- **Vector Embeddings:** Currently using placeholder; integrate sentence-transformers or OpenAI embeddings in production

## 🐛 Troubleshooting

### Backend Issues
- **ModuleNotFoundError:** Ensure venv is activated and requirements installed
- **Connection refused:** Check if backend is running on port 8000
- **Groq API errors:** Verify API key and rate limits

### Frontend Issues
- **CORS errors:** Backend CORS middleware is configured for localhost:3000
- **Port already in use:** Change port in vite.config.js
- **API not responding:** Verify backend is running

## 📄 License

MIT License - See LICENSE file

## 👥 Contact

For questions or contributions, please open an issue or pull request.

---

**Built with ❤️ for Banking Credit Analysis**
