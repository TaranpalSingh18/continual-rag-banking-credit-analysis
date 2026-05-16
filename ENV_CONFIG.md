# Environment configuration examples

## Backend Environment (.env)
```
GROQ_API_KEY=gsk_your_key_here
GROQ_MODEL=mixtral-8x7b-32768
DATABASE_URL=sqlite:///./credit_analysis.db
FAISS_INDEX_PATH=./data/faiss_index
ARCHIVE_INDEX_PATH=./data/archive_index
METADATA_STORE_PATH=./data/metadata_store
CONFLICT_THRESHOLD=0.75
EMBEDDING_MODEL=all-MiniLM-L6-v2
LOG_LEVEL=INFO
DEBUG=False
RBI_API_BASE=https://api.rbi.org.in
SEBI_API_BASE=https://api.sebi.gov.in
NSE_API_BASE=https://api.nseindia.com
```

## External API Integration

### RBI (Reserve Bank of India)
- Base URL: https://api.rbi.org.in
- Endpoint: /circulars/latest
- Purpose: Fetch latest regulatory circulars

### SEBI (Securities and Exchange Board)
- Base URL: https://api.sebi.gov.in
- Purpose: Fetch market regulations

### NSE (National Stock Exchange)
- Base URL: https://api.nseindia.com
- Endpoint: /market-data/indices
- Purpose: Fetch market reports and indices

## Getting Groq API Key

1. Visit https://console.groq.com/
2. Sign up or log in
3. Go to API Keys section
4. Create new API key
5. Copy and paste into .env file

## Database Configuration

- **SQLite (Development):** `sqlite:///./credit_analysis.db`
- **PostgreSQL (Production):** `postgresql://user:password@localhost/dbname`

Update `DATABASE_URL` in .env for your environment.
