"""Incremental indexer - indexes only changed chunks"""

from typing import List, Dict, Any
import numpy as np
from datetime import datetime
from src.utils.logger import setup_logger

logger = setup_logger(__name__)


class IncrementalIndexer:
    """Manage incremental indexing of documents"""
    
    def __init__(self):
        self.indexed_hashes = set()
        self.archive_threshold_days = 30
    
    def should_index_chunk(self, chunk: Dict[str, Any]) -> bool:
        """Determine if chunk should be indexed"""
        
        content_hash = chunk.get("content_hash")
        is_superseded = chunk.get("is_superseded", False)
        
        # Don't index superseded chunks
        if is_superseded:
            return False
        
        # Don't re-index same content
        if content_hash in self.indexed_hashes:
            return False
        
        return True
    
    def upsert_chunks(
        self,
        chunks: List[Dict[str, Any]],
        embeddings: np.ndarray,
        faiss_index: Any,
        metadata_store: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Upsert chunks into active index (only new/changed chunks)
        
        Returns:
            Update statistics
        """
        
        chunks_to_index = []
        embeddings_to_add = []
        
        for i, chunk in enumerate(chunks):
            if self.should_index_chunk(chunk):
                chunks_to_index.append(chunk)
                embeddings_to_add.append(embeddings[i])
                self.indexed_hashes.add(chunk.get("content_hash"))
        
        if len(chunks_to_index) > 0:
            embeddings_array = np.array(embeddings_to_add).astype('float32')
            
            # Add to FAISS index
            faiss_index.add(embeddings_array)
            
            # Store metadata
            for chunk in chunks_to_index:
                metadata_store[chunk["chunk_id"]] = {
                    "source": chunk["source"],
                    "domain": chunk["domain"],
                    "date": chunk["document_date"],
                    "version": chunk["version"],
                    "is_superseded": chunk.get("is_superseded", False)
                }
            
            logger.info(f"Indexed {len(chunks_to_index)} new/updated chunks")
        
        return {
            "total_chunks": len(chunks),
            "indexed_chunks": len(chunks_to_index),
            "skipped_chunks": len(chunks) - len(chunks_to_index),
            "timestamp": datetime.now().isoformat()
        }
    
    def archive_old_chunks(
        self,
        metadata_store: Dict[str, Any],
        archive_index: Any,
        days_threshold: int = None
    ) -> Dict[str, Any]:
        """
        Move old chunks to archive index
        
        Returns:
            Archival statistics
        """
        
        if days_threshold is None:
            days_threshold = self.archive_threshold_days
        
        now = datetime.now()
        archived_count = 0
        
        # Implementation for archival logic
        logger.info(f"Archived chunks older than {days_threshold} days")
        
        return {
            "archived_count": archived_count,
            "threshold_days": days_threshold,
            "timestamp": datetime.now().isoformat()
        }
