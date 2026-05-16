# Architecture & System Design

## 🏗️ System Overview

The Continual RAG Agent is a comprehensive credit analysis system that addresses key challenges in banking AI:

### Core Challenges Solved

1. **Static Knowledge Problem**
   - Traditional RAG systems index once and go stale
   - Solution: Continuous incremental ingestion with metadata timestamps

2. **Conflicting Information**
   - New regulations override older rules
   - Solution: Conflict detector identifies and flags superseded documents

3. **Catastrophic Forgetting**
   - Models forget previously correct answers
   - Solution: Retention tester benchmarks memory consistency

4. **Lack of Temporal Reasoning**
   - Can't compare current vs. historical data
   - Solution: Dual-path retriever searches active and archive indexes

## 🔄 Pipeline Architecture

### Phase 1: Ingestion & Conflict Management

```
External APIs (RBI, SEBI, NSE)
        ↓
  [Data Fetcher]
        ↓
  [Metadata Tagger] → Add source, date, version, domain
        ↓
  [Conflict Detector] → Check for superseded rules
        ↓
  [Incremental Indexer] → Update FAISS (no full re-index)
        ↓
  Active Index (FAISS) + Archive Index (Historical)
```

**Key Features:**
- Handles 1000s of documents daily
- Incremental updates (5-10% of documents change)
- Metadata preserved for auditing
- Conflict flags prevent hallucinations

### Phase 2: Query & Retrieval

```
Analyst Query
        ↓
  [Query Processor] → Decompose, add filters
        ↓
  [Dual-Path Retriever]
   /                    \
Current (Active)    Historical (Archive)
  \                    /
   ↓
  [Context Re-Ranker] → Score by recency, relevance
        ↓
Ranked Context Window
```

**Key Features:**
- Searches both current and historical data
- Temporal context for trend analysis
- Re-ranking by domain and recency
- Handles conflicting information

### Phase 3: LLM Reasoning & Analysis

```
Ranked Context + Customer Data
        ↓
  [Credit Analysis Agent]
        │
        ├─ LangChain chains
        ├─ LangGraph for workflows
        └─ Groq LLM (Mixtral-8x7b)
        ↓
Grounded Credit Analysis with Citations
        ↓
  [Agent Memory] → Store for future reference
```

**Key Features:**
- Explicit citation of sources
- Conflict resolution reasoning
- Memory storage prevents forgetting
- Supports temporal comparisons

### Phase 4: Continuous Evaluation

```
Output Generated
        ↓
   [Retention Tester]         [Drift Monitor]
        ↓                           ↓
  Check consistency          Track distribution shift
  vs. baseline               KL divergence analysis
        ↓                           ↓
  Memory Health Score    Output Quality Trend
        ↓                           ↓
        └──→ [Alert System] ←──┘
                  ↓
          Alert if degradation
```

**Key Features:**
- Real-time quality tracking
- Forgetting detection
- Statistical drift analysis
- Alert triggering

## 📊 Component Deep-Dive

### 1. Data Fetcher
- **Purpose:** Integrate external data sources
- **Inputs:** API endpoints (RBI, SEBI, NSE)
- **Outputs:** Regulatory updates, financial data, market reports
- **Technology:** AsyncIO, Httpx

### 2. Metadata Tagger
- **Purpose:** Enrich documents with metadata
- **Metadata:** Source, date, version, domain, hash
- **Domain Detection:** Keyword-based classification
- **Output:** Enriched chunks with metadata

### 3. Conflict Detector
- **Purpose:** Identify contradictions and superseded rules
- **Methods:** Similarity matching, keyword pattern detection
- **Output:** Conflict flags and relationships

### 4. Incremental Indexer
- **Purpose:** Update FAISS index with only changed chunks
- **Strategy:** Hash-based change detection
- **Benefit:** 10-100x faster than full re-indexing
- **Manages:** Active and Archive indexes

### 5. Dual-Path Retriever
- **Current Path:** Active index (recent documents)
- **Historical Path:** Archive index (older documents)
- **Combination:** Returns both perspectives
- **Ranking:** Re-ranks by recency and domain

### 6. Context Re-Ranker
- **Factors:** Recency, domain relevance, conflict status
- **Score:** Combined relevance metric
- **Output:** Top K results in priority order

### 7. Credit Analysis Agent
- **Framework:** LangChain + LangGraph
- **LLM:** Groq Mixtral-8x7b
- **Memory:** Stores analyses for recall
- **Output:** Grounded analysis with citations

### 8. Retention Tester
- **Benchmark:** Known Q&A pairs
- **Metric:** Consistency score (0-1)
- **Threshold:** 0.7 for healthy memory
- **Alert:** If consistency drops

### 9. Drift Monitor
- **Tracks:** Confidence, citations, recommendations
- **Method:** KL divergence from baseline
- **Threshold:** 0.15 for drift detection
- **Output:** Distribution shift alerts

## 🗄️ Data Storage

### FAISS Indexes
- **Active Index:** Current regulatory and market data
- **Archive Index:** Historical data for temporal analysis
- **Format:** FAISS binary files
- **Embedding:** 384-dimensional vectors

### Metadata Store
- **Format:** JSON/SQLite
- **Stores:** Document lineage, conflict relationships
- **Used:** For auditing and citation

### SQLite Database
- **Stores:** Queries, analyses, metrics
- **Development:** Local SQLite
- **Production:** PostgreSQL recommended

## 🔗 Integration Points

### External APIs
```python
# RBI API
GET /api/rbi_api/circulars/latest
Response: [{"id": "...", "content": "...", "date": "..."}]

# SEBI API  
GET /api/sebi_api/regulations
Response: [{"regulation": "...", "effective_date": "..."}]

# NSE API
GET /api/nse_api/market-data/indices
Response: [{"index": "NIFTY50", "value": "..."}]
```

### Backend API
```
POST /api/analyze-credit
POST /api/ingest
GET  /api/memory/recall
GET  /api/evaluate/retention
GET  /api/evaluate/drift
```

## 📈 Performance Characteristics

### Ingestion
- **Throughput:** 100-1000 documents/day
- **Latency:** ~100ms per document
- **Storage:** ~1KB per chunk (metadata + hash)

### Query
- **Latency:** 500-2000ms (including LLM)
- **Throughput:** 100+ concurrent queries
- **Context Size:** Top 10 current + 5 historical

### Memory
- **RAM:** ~2GB for 10K documents indexed
- **FAISS Index:** ~400MB per 100K documents
- **Metadata:** ~100MB per 100K documents

## 🔐 Security Model

### API Security
- CORS restricted to localhost:3000 (dev)
- API key validation for external endpoints
- Error messages don't expose internals

### Data Security
- Metadata preserved for auditing
- No sensitive data in logs
- Groq API key in .env (not in code)

### Access Control
- Simple authentication ready (add as needed)
- Role-based permissions ready
- Audit trails via metadata

## 🎯 Deployment Architecture

### Development
```
Local Machine
├── Backend (.venv, port 8000)
└── Frontend (node_modules, port 3000)
```

### Production
```
Cloud Provider (AWS/GCP/Azure)
├── Backend (Docker, 3x replicas, load balanced)
├── Frontend (CDN + static hosting)
├── PostgreSQL (RDS/Cloud SQL)
├── FAISS Indexes (EBS/Persistent volume)
└── Monitoring (CloudWatch/Stackdriver)
```

## 📊 Metrics & Monitoring

### System Metrics
- Query latency (p50, p95, p99)
- Index size and update frequency
- Memory consistency score
- Output drift KL divergence

### Business Metrics
- Credit analysis accuracy
- Regulatory compliance
- False positive/negative rates
- User satisfaction

## 🚀 Scalability Strategy

### Current (Single Machine)
- FAISS in-memory
- SQLite database
- Local file storage

### Medium Scale (100K+ documents)
- Distributed FAISS indices
- PostgreSQL backend
- S3/Cloud storage

### Large Scale (1M+ documents)
- GPU FAISS indices
- Sharded databases
- Distributed search
- Message queues (Kafka/RabbitMQ)

---

## 🎓 Key Concepts

### Incremental Indexing
Only new/changed documents are indexed, avoiding the costly process of rebuilding the entire index. Uses content hashing for change detection.

### Dual-Path Retrieval
Searches both active (current) and archive (historical) indexes simultaneously, enabling temporal reasoning and trend analysis.

### Catastrophic Forgetting Prevention
Continuously tests the agent's memory against baseline Q&A pairs to detect when answers degrade over time.

### Conflict Resolution
Automatically detects when new documents supersede or contradict existing ones, flagging them to prevent the LLM from using outdated information.

### Drift Monitoring
Tracks statistical properties of outputs (confidence, citations, recommendations) to detect quality degradation before users notice.

---

Last Updated: January 2024
