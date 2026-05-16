"""Dual-path retriever - searches active and archive indexes simultaneously"""

from typing import List, Dict, Any, Tuple
import numpy as np
from src.utils.logger import setup_logger

logger = setup_logger(__name__)


class DualPathRetriever:
    """Search current and historical context"""
    
    def __init__(
        self,
        k_active: int = 10,
        k_archive: int = 5
    ):
        self.k_active = k_active
        self.k_archive = k_archive
    
    def retrieve(
        self,
        query_embedding: np.ndarray,
        active_index: Any,
        archive_index: Any,
        metadata_store: Dict[str, Any],
        active_metadata: Dict[str, Any],
        archive_metadata: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Retrieve from both active and archive indexes
        
        Returns:
            Combined results with current and historical context
        """
        
        # Search active index (current documents)
        active_results = self._search_index(
            query_embedding,
            active_index,
            self.k_active,
            active_metadata,
            "active"
        )
        
        # Search archive index (historical documents)
        archive_results = self._search_index(
            query_embedding,
            archive_index,
            self.k_archive,
            archive_metadata,
            "archive"
        )
        
        logger.info(
            f"Retrieved {len(active_results)} active and "
            f"{len(archive_results)} archive results"
        )
        
        return {
            "active_context": active_results,
            "historical_context": archive_results,
            "query_embedding_shape": query_embedding.shape
        }
    
    def _search_index(
        self,
        query_embedding: np.ndarray,
        index: Any,
        k: int,
        metadata: Dict[str, Any],
        source_type: str
    ) -> List[Dict[str, Any]]:
        """Search a FAISS index"""
        
        if index.ntotal == 0:
            return []
        
        # Ensure query embedding is float32
        query_embedding = np.array(query_embedding).astype('float32').reshape(1, -1)
        
        # Search index
        distances, indices = index.search(query_embedding, min(k, index.ntotal))
        
        results = []
        for idx, distance in zip(indices[0], distances[0]):
            chunk_id = list(metadata.keys())[idx] if idx < len(metadata) else f"chunk_{idx}"
            
            results.append({
                "chunk_id": chunk_id,
                "similarity_score": 1 - (distance / 1000),  # Normalize distance
                "source_type": source_type,
                "metadata": metadata.get(chunk_id, {})
            })
        
        return results
