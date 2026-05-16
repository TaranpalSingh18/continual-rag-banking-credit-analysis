# Project Structure & Files Reference

## 📁 Directory Structure

```
agentic_ai/
├── Backend/                          # Python FastAPI Backend
│   ├── src/
│   │   ├── api/
│   │   │   ├── __init__.py
│   │   │   ├── pipeline.py          # RAG Pipeline Orchestration
│   │   │   └── routes.py            # FastAPI Routes & Endpoints
│   │   ├── agents/
│   │   │   ├── __init__.py
│   │   │   └── credit_agent.py      # LangChain Agent with Memory
│   │   ├── config/
│   │   │   ├── __init__.py
│   │   │   └── settings.py          # Configuration & Environment
│   │   ├── conflict_detection/
│   │   │   ├── __init__.py
│   │   │   └── detector.py          # Conflict Detection Logic
│   │   ├── data_sources/
│   │   │   ├── __init__.py
│   │   │   └── fetcher.py           # External API Integration
│   │   ├── evaluation/
│   │   │   ├── __init__.py
│   │   │   ├── retention_tester.py  # Catastrophic Forgetting Detection
│   │   │   └── drift_monitor.py     # Output Quality Monitoring
│   │   ├── indexing/
│   │   │   ├── __init__.py
│   │   │   └── incremental_indexer.py  # FAISS Incremental Indexing
│   │   ├── ingestion/
│   │   │   ├── __init__.py
│   │   │   └── metadata_tagger.py   # Document Metadata Tagging
│   │   ├── retrieval/
│   │   │   ├── __init__.py
│   │   │   └── dual_path_retriever.py  # Active + Archive Search
│   │   └── utils/
│   │       ├── __init__.py
│   │       └── logger.py            # Logging Setup
│   ├── tests/
│   │   ├── __init__.py
│   │   └── test_pipeline.py         # Unit Tests
│   ├── main.py                      # FastAPI Entry Point
│   ├── requirements.txt             # Python Dependencies
│   ├── .env                         # Environment Variables
│   ├── .gitignore                   # Git Configuration
│   ├── README.md                    # Backend Documentation
│   ├── setup.bat                    # Windows Setup Script
│   ├── setup.sh                     # Unix Setup Script
│   ├── example_usage.py             # Example Usage Script
│   └── Dockerfile                   # Docker Configuration
│
├── Frontend/                         # React.js Frontend
│   ├── src/
│   │   ├── pages/
│   │   │   ├── QueryInterface.jsx   # Credit Analysis Interface
│   │   │   ├── DriftMonitoring.jsx  # Drift & Retention Dashboard
│   │   │   └── MemoryViewer.jsx     # Agent Memory Explorer
│   │   ├── services/
│   │   │   ├── index.js
│   │   │   └── api.js               # API Client Service
│   │   ├── styles/
│   │   │   ├── index.css            # Global Styles
│   │   │   ├── App.css              # App Styles
│   │   │   ├── QueryInterface.css   # Query Interface Styles
│   │   │   ├── DriftMonitoring.css  # Drift Monitoring Styles
│   │   │   └── MemoryViewer.css     # Memory Viewer Styles
│   │   ├── App.jsx                  # Main App Component
│   │   └── main.jsx                 # React Entry Point
│   ├── public/
│   │   └── index.html               # HTML Template
│   ├── package.json                 # Node Dependencies
│   ├── vite.config.js               # Vite Configuration
│   ├── tsconfig.json                # TypeScript Configuration
│   ├── .gitignore                   # Git Configuration
│   ├── README.md                    # Frontend Documentation
│   ├── setup.bat                    # Windows Setup Script
│   ├── setup.sh                     # Unix Setup Script
│   └── Dockerfile                   # Docker Configuration
│
├── README.md                         # Main Project Documentation
├── QUICKSTART.md                     # Quick Start Guide
├── ENV_CONFIG.md                     # Environment Configuration
├── docker-compose.yml                # Docker Compose Setup
├── agentci_ai.pptx                   # Architecture Presentation
└── PROJECT_STRUCTURE.md              # This File
```

## 📄 Key Files Description

### Backend

#### Core Pipeline
- **`src/api/pipeline.py`** (298 lines)
  - Orchestrates the complete RAG pipeline
  - Manages document ingestion
  - Handles query processing
  - Coordinates all components

#### LLM & Memory
- **`src/agents/credit_agent.py`** (125 lines)
  - LangChain-based credit analysis agent
  - Memory management for preventing forgetting
  - Integration with Groq API
  - Context building and analysis

#### Data Handling
- **`src/data_sources/fetcher.py`** (80 lines)
  - RBI circular fetching
  - Customer financial data retrieval
  - Market report integration
  - Async API calls
  
- **`src/ingestion/metadata_tagger.py`** (100 lines)
  - Document metadata enrichment
  - Domain auto-detection
  - Chunk versioning

#### Search & Indexing
- **`src/indexing/incremental_indexer.py`** (90 lines)
  - FAISS incremental indexing
  - Prevents redundant re-indexing
  - Active/Archive index management
  
- **`src/retrieval/dual_path_retriever.py`** (85 lines)
  - Simultaneous current and historical search
  - Temporal reasoning
  - Result ranking

#### Quality Assurance
- **`src/conflict_detection/detector.py`** (110 lines)
  - Conflict and contradiction detection
  - Superseding rule identification
  - Document safety validation
  
- **`src/evaluation/retention_tester.py`** (95 lines)
  - Catastrophic forgetting detection
  - Answer consistency checking
  - Benchmark testing
  
- **`src/evaluation/drift_monitor.py`** (125 lines)
  - Output quality tracking
  - Distribution shift detection
  - Alert system

#### API & Configuration
- **`src/api/routes.py`** (75 lines)
  - FastAPI route definitions
  - Request/response models
  - Error handling

- **`src/config/settings.py`** (50 lines)
  - Pydantic settings
  - Environment configuration
  - External API URLs

### Frontend

#### Pages
- **`src/pages/QueryInterface.jsx`** (150 lines)
  - Credit analysis query form
  - Result display
  - Component information cards

- **`src/pages/DriftMonitoring.jsx`** (180 lines)
  - Drift detection visualization
  - Retention test results
  - Alert display
  - Metric tracking

- **`src/pages/MemoryViewer.jsx`** (200 lines)
  - Memory search interface
  - Memory statistics
  - Forgetting detection display

#### Services
- **`src/services/api.js`** (60 lines)
  - Axios client configuration
  - API endpoint methods
  - Error handling

#### Styling
- Global CSS with design system (CSS variables)
- Component-specific styling
- Responsive design
- Dark/Light mode compatible

### Configuration & Docs
- **`.env`** - Environment variables (Groq API key, paths, settings)
- **`requirements.txt`** - Python dependencies
- **`package.json`** - Node.js dependencies
- **`docker-compose.yml`** - Multi-container setup
- **`setup.bat`/`setup.sh`** - Automated setup scripts
- **`README.md`** - Complete documentation
- **`QUICKSTART.md`** - Quick start guide

## 🔄 Component Interactions

```
Data Sources → Metadata Tagger → Conflict Detector
                                        ↓
                           Incremental Indexer
                                ↓
                    Active Index + Archive Index
                                ↓
Query → Query Processor → Dual-Path Retriever
                                ↓
                        Context Re-Ranker
                                ↓
                    Credit Analysis Agent (LLM)
                                ↓
            Retention Tester + Drift Monitor
                                ↓
                    Memory Storage & Output
```

## 📊 Key Metrics & Features

### Evaluation Framework
- Retention Score: Answer consistency %
- KL Divergence: Distribution shift
- Citation Count: Source references
- Forgetting Events: Memory lapses detected
- Output Confidence: Model confidence tracking

### Memory Management
- Conversation history
- Query-answer pairs
- Baseline comparisons
- Temporal tracking

### External APIs
- RBI circulars (regulatory)
- SEBI guidelines (securities)
- NSE data (market)
- Banking data sources

## 🚀 Deployment

### Local Development
```bash
# Terminal 1 - Backend
cd Backend
.venv\Scripts\activate  # Windows or source .venv/bin/activate
python main.py

# Terminal 2 - Frontend
cd Frontend
npm run dev
```

### Docker
```bash
docker-compose up
```

### Production
- Build React app: `npm run build`
- Deploy to static host (Vercel, Netlify, S3)
- Deploy FastAPI with Gunicorn/Uvicorn
- Setup PostgreSQL for database
- Configure Nginx reverse proxy

## 📝 Development Guidelines

### Adding New Features

1. **Backend Component:**
   - Create module in `src/`
   - Add tests in `tests/`
   - Update API routes
   - Document in docstrings

2. **Frontend Component:**
   - Create in `src/pages/` or `src/components/`
   - Add styles in `src/styles/`
   - Update API service if needed
   - Test in dev environment

### Environment Variables
- Always use `.env` for secrets
- Never commit `.env` to git
- Document in `ENV_CONFIG.md`
- Use defaults for public values

## 🔐 Security Considerations

- API keys stored in `.env` (not in code)
- CORS configured for localhost:3000
- Input validation on all endpoints
- Error messages don't expose system details
- Rate limiting ready (implement if needed)

## 📈 Scalability

### For Higher Load
1. Use PostgreSQL instead of SQLite
2. Deploy backend with Gunicorn/multiple workers
3. Add Redis for caching
4. Use CDN for frontend
5. Implement API rate limiting
6. Add request queueing

### For More Data
1. Scale FAISS index (use GPU version)
2. Implement batch processing
3. Add data archiving strategy
4. Use distributed indexing

## 📚 References

- [LangChain Documentation](https://python.langchain.com/)
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [Groq API](https://groq.com/)
- [FAISS Documentation](https://github.com/facebookresearch/faiss)
- [FastAPI](https://fastapi.tiangolo.com/)
- [React Documentation](https://react.dev/)
- [Vite](https://vitejs.dev/)

---

Last Updated: January 2024
Version: 1.0.0
