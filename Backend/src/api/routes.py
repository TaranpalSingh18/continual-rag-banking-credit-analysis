"""FastAPI routes for RAG system"""

from fastapi import APIRouter, HTTPException, Query, File, UploadFile
from typing import List, Dict, Any, Optional
from pydantic import BaseModel
import numpy as np
from src.utils.logger import setup_logger

logger = setup_logger(__name__)

router = APIRouter(prefix="/api", tags=["RAG"])

# Lazy-loaded pipeline
_pipeline: Optional['RAGPipeline'] = None


def get_pipeline():
    """Get or create the RAG pipeline"""
    global _pipeline
    if _pipeline is None:
        from src.api.pipeline import RAGPipeline
        _pipeline = RAGPipeline()
    return _pipeline


# Request/Response Models
class DocumentIngestionRequest(BaseModel):
    documents: Dict[str, str]
    source_type: str = "regulatory"


class CreditAnalysisRequest(BaseModel):
    query: str
    customer_id: str = None
    domain: str = "credit"


class ConflictCheckResponse(BaseModel):
    has_conflict: bool
    conflicting_chunks: List[str]
    reason: str


@router.post("/ingest")
async def ingest_documents(request: DocumentIngestionRequest):
    """Ingest and index documents with conflict detection"""
    try:
        pipeline = get_pipeline()
        stats = await pipeline.ingest_and_index(request.documents)
        return {"success": True, "stats": stats}
    except Exception as e:
        logger.error(f"Ingestion error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/ingest-file")
async def ingest_file(file: UploadFile = File(...), source_type: str = "regulatory"):
    """Ingest a single uploaded file (text) and index it"""
    try:
        content = await file.read()
        try:
            text = content.decode('utf-8')
        except Exception:
            text = content.decode('latin-1', errors='ignore')

        pipeline = get_pipeline()
        stats = await pipeline.ingest_and_index({file.filename: text})
        return {"success": True, "stats": stats}
    except Exception as e:
        logger.error(f"File ingestion error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/analyze-credit")
async def analyze_credit(request: CreditAnalysisRequest):
    """Analyze credit using RAG"""
    try:
        pipeline = get_pipeline()
        result = await pipeline.process_query(
            query=request.query,
            customer_id=request.customer_id
        )
        return {"success": True, "analysis": result}
    except Exception as e:
        logger.error(f"Credit analysis error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/memory/recall")
async def recall_memory(query: str = Query(...)):
    """Recall memories from agent"""
    try:
        pipeline = get_pipeline()
        memory = pipeline.credit_agent.recall_memory(query)
        return {"query": query, "memory": memory}
    except Exception as e:
        logger.error(f"Memory recall error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/evaluate/retention")
async def evaluate_retention():
    """Run retention tests"""
    try:
        pipeline = get_pipeline()
        results = await pipeline.run_evaluation()
        return results.get("retention_test", results)
    except Exception as e:
        logger.error(f"Retention test error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/evaluate/drift")
async def evaluate_drift():
    """Check for drift in outputs"""
    try:
        pipeline = get_pipeline()
        results = await pipeline.run_evaluation()
        return results.get("drift_monitor", results)
    except Exception as e:
        logger.error(f"Drift check error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "RAG Credit Analysis Agent",
        "version": "1.0.0"
    }
