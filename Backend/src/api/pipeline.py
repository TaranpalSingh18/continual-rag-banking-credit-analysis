"""RAG pipeline orchestration"""

import numpy as np
from typing import Dict, Any
from src.data_sources.fetcher import DataFetcher
from src.ingestion.metadata_tagger import MetadataTagger
from src.conflict_detection.detector import ConflictDetector
from src.indexing.incremental_indexer import IncrementalIndexer
from src.retrieval.dual_path_retriever import DualPathRetriever
from src.agents.credit_agent import CreditAnalysisAgent
from src.config.mongodb import get_db
from src.utils.logger import setup_logger
from datetime import datetime
from bson import ObjectId

logger = setup_logger(__name__)


class RAGPipeline:
    """Orchestrate the complete RAG pipeline"""
    
    def __init__(self):
        self.data_fetcher = DataFetcher()
        self.metadata_tagger = MetadataTagger()
        self.conflict_detector = ConflictDetector()
        self.incremental_indexer = IncrementalIndexer()
        self.dual_path_retriever = DualPathRetriever()
        self.credit_agent = CreditAnalysisAgent()
        
        # Initialize FAISS indexes (lazy - created on first use)
        self.active_index = None
        self.archive_index = None
        self.db = None
        
        # Try to get database connection
        try:
            self.db = get_db()
            logger.info("Connected to MongoDB in RAGPipeline")
        except RuntimeError as e:
            logger.warning(f"MongoDB not yet initialized: {e}")
            self.db = None
    
    def _ensure_indexes(self):
        """Ensure FAISS indexes are initialized"""
        import faiss
        
        if self.active_index is None:
            # Create a new FAISS index with 384 dimensions (default embedding size)
            self.active_index = faiss.IndexFlatL2(384)
            logger.info("Initialized active FAISS index")
        
        if self.archive_index is None:
            self.archive_index = faiss.IndexFlatL2(384)
            logger.info("Initialized archive FAISS index")
    
    async def store_metadata(self, chunk_data: Dict[str, Any]) -> str:
        """Store chunk metadata in MongoDB"""
        if self.db is None:
            logger.warning("MongoDB not connected, skipping metadata storage")
            return "no-db-id"
        
        try:
            result = await self.db.metadata.insert_one({
                **chunk_data,
                "created_at": datetime.utcnow(),
                "updated_at": datetime.utcnow()
            })
            return str(result.inserted_id)
        except Exception as e:
            logger.error(f"Error storing metadata: {e}")
            return "error-id"
    
    async def get_metadata(self, metadata_id: str) -> Dict[str, Any]:
        """Retrieve metadata from MongoDB"""
        try:
            return await self.db.metadata.find_one({"_id": ObjectId(metadata_id)})
        except Exception as e:
            logger.error(f"Error retrieving metadata: {e}")
            return None
    
    async def store_query_result(self, result: Dict[str, Any]) -> str:
        """Store query result in MongoDB"""
        if self.db is None:
            logger.warning("MongoDB not connected, skipping query result storage")
            return "no-db-result"
        
        try:
            result["timestamp"] = datetime.utcnow()
            doc = await self.db.query_results.insert_one(result)
            return str(doc.inserted_id)
        except Exception as e:
            logger.error(f"Error storing query result: {e}")
            return "error-result"
    
    async def ingest_and_index(self, documents: Dict[str, str]) -> Dict[str, Any]:
        """
        Ingest documents and update indexes
        
        Args:
            documents: Dict with source -> content
        
        Returns:
            Ingestion statistics
        """
        self._ensure_indexes()
        
        all_chunks = []
        all_embeddings = []
        metadata_ids = []
        
        logger.info(f"Starting ingestion of {len(documents)} documents")
        
        for source, content in documents.items():
            # Tag metadata
            chunks = self.metadata_tagger.tag_document(
                content=content,
                source=source
            )
            
            # Detect conflicts and store in MongoDB
            # Fetch a small set of active chunks from MongoDB to compare against
            active_chunks = []
            active_index_embeddings = np.array([])
            if self.db is not None:
                try:
                    cursor = self.db.metadata.find({"is_superseded": {"$ne": True}}).sort("created_at", -1).limit(10)
                    active_chunks = await cursor.to_list(length=10)
                    if len(active_chunks) > 0:
                        # Create placeholder embeddings aligned to active_chunks length
                        active_index_embeddings = np.random.rand(len(active_chunks), 384)
                    else:
                        active_index_embeddings = np.array([])
                except Exception as e:
                    logger.warning(f"Could not fetch active chunks for conflict detection: {e}")
                    active_chunks = []
                    active_index_embeddings = np.array([])

            for chunk in chunks:
                # Only run conflict detection when we have matching active chunks/embeddings
                if getattr(active_index_embeddings, 'size', 0) and len(active_chunks) == active_index_embeddings.shape[0]:
                    has_conflict, conflicting_ids, reason = self.conflict_detector.detect_conflicts(
                        new_chunk_embedding=np.random.rand(384),  # Placeholder embedding
                        active_index_embeddings=active_index_embeddings,
                        new_chunk_text=content,
                        active_chunks=active_chunks
                    )
                else:
                    has_conflict, conflicting_ids, reason = (False, [], "")

                if has_conflict:
                    chunk["is_superseded"] = True
                    chunk["superseded_by"] = conflicting_ids[0] if conflicting_ids else None

                # Store chunk metadata in MongoDB
                metadata_id = await self.store_metadata(chunk)
                metadata_ids.append(metadata_id)
            
            all_chunks.extend(chunks)
            all_embeddings.extend([np.random.rand(384) for _ in chunks])
        
        # Index chunks
        if all_chunks and self.active_index is not None:
            indexing_stats = self.incremental_indexer.upsert_chunks(
                chunks=[c if isinstance(c, dict) else c.__dict__ for c in all_chunks],
                embeddings=np.array(all_embeddings),
                faiss_index=self.active_index,
                metadata_store={}  # FAISS internal store only
            )
        else:
            indexing_stats = {"total_chunks": len(all_chunks), "indexed_chunks": 0}
        
        indexing_stats["metadata_ids"] = metadata_ids
        logger.info(f"Ingestion completed. Stats: {indexing_stats}")
        return indexing_stats
    
    async def process_query(
        self,
        query: str,
        query_embedding: np.ndarray = None,
        customer_id: str = None
    ) -> Dict[str, Any]:
        """
        Process analyst query end-to-end
        
        Returns:
            Credit analysis report
        """
        self._ensure_indexes()
        
        logger.info(f"Processing query: {query}")
        
        # Use placeholder embedding if not provided
        if query_embedding is None:
            query_embedding = np.random.rand(384).astype('float32')
        
        # Retrieve context
        retrieval_results = self.dual_path_retriever.retrieve(
            query_embedding=query_embedding,
            active_index=self.active_index,
            archive_index=self.archive_index,
            metadata_store={},  # FAISS internal store
            active_metadata={},  # Empty - will fetch from MongoDB
            archive_metadata={}  # Empty - will fetch from MongoDB
        )
        
        # Get customer financials if provided
        customer_financials = {}
        if customer_id:
            customer_financials = await self.data_fetcher.fetch_customer_financials(customer_id)
        
        # Analyze credit
        analysis_result = self.credit_agent.analyze_credit(
            query=query,
            active_context=retrieval_results.get("active_context", []),
            historical_context=retrieval_results.get("historical_context", []),
            customer_financials=customer_financials
        )
        
        # Store query result in MongoDB
        result_doc = {
            "query": query,
            "customer_id": customer_id,
            "analysis": analysis_result,
            "retrieval_results": retrieval_results
        }
        result_id = await self.store_query_result(result_doc)
        analysis_result["result_id"] = result_id
        
        return analysis_result
    
    async def run_evaluation(self) -> Dict[str, Any]:
        """Run retention and drift evaluation"""
        logger.info("Running evaluation tests")

        if self.db is None:
            return {"retention_test": "Pending", "drift_monitor": "Pending"}

        # Basic retention metric: number of memories vs queries
        try:
            total_queries = await self.db.query_results.count_documents({})
            total_memories = await self.db.memory.count_documents({})

            # Recent query sample for drift-like metric
            recent = await self.db.query_results.find().sort("timestamp", -1).limit(100).to_list(length=100)
            recent_count = len(recent)
            sources_cited = 0
            for r in recent:
                analysis = r.get("analysis") if isinstance(r, dict) else None
                if analysis and isinstance(analysis, dict):
                    if analysis.get("sources_cited"):
                        if len(analysis.get("sources_cited")) > 0:
                            sources_cited += 1

            sources_cited_pct = (sources_cited / recent_count) if recent_count > 0 else 0.0

            retention_score = (total_memories / (total_queries + 1)) if total_queries >= 0 else 0.0

            return {
                "retention_test": {
                    "total_queries": total_queries,
                    "total_memories": total_memories,
                    "retention_score": retention_score
                },
                "drift_monitor": {
                    "recent_sample": recent_count,
                    "sources_cited_pct": sources_cited_pct
                }
            }
        except Exception as e:
            logger.error(f"Evaluation error: {e}")
            return {"retention_test": "Error", "drift_monitor": "Error"}
