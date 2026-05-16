"""Conflict detection - identifies superseded rules and contradictions"""

from typing import List, Dict, Tuple, Any
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from src.utils.logger import setup_logger

logger = setup_logger(__name__)


class ConflictDetector:
    """Detect conflicts and superseding documents"""
    
    def __init__(self, similarity_threshold: float = 0.75):
        self.similarity_threshold = similarity_threshold
    
    def detect_conflicts(
        self,
        new_chunk_embedding: np.ndarray,
        active_index_embeddings: np.ndarray,
        new_chunk_text: str,
        active_chunks: List[Dict[str, Any]]
    ) -> Tuple[bool, List[str], str]:
        """
        Detect if new chunk conflicts with active index
        
        Returns:
            (has_conflict, conflicting_chunk_ids, conflict_reason)
        """
        
        if len(active_index_embeddings) == 0:
            return False, [], ""
        
        # Calculate similarity scores
        similarities = cosine_similarity(
            new_chunk_embedding.reshape(1, -1),
            active_index_embeddings
        )[0]
        
        # Find similar chunks
        similar_indices = np.where(similarities > self.similarity_threshold)[0]
        
        if len(similar_indices) == 0:
            return False, [], ""
        
        conflicting_ids = []
        conflict_reason = ""
        
        for idx in similar_indices:
            chunk = active_chunks[idx]
            
            # Check if newer document might supersede older one
            if self._is_superseding(chunk, new_chunk_text):
                conflicting_ids.append(chunk["chunk_id"])
                conflict_reason = "supersedes"
            elif self._is_contradicting(chunk, new_chunk_text):
                conflicting_ids.append(chunk["chunk_id"])
                conflict_reason = "contradicts"
        
        has_conflict = len(conflicting_ids) > 0
        logger.info(f"Conflict detection result: {has_conflict}, conflicts: {len(conflicting_ids)}")
        
        return has_conflict, conflicting_ids, conflict_reason
    
    def _is_superseding(self, old_chunk: Dict, new_text: str) -> bool:
        """Check if new document supersedes old one"""
        
        superseding_keywords = [
            "replaced", "superseded", "amended", "revised",
            "effective immediately", "circular cancelled", "override"
        ]
        
        return any(keyword in new_text.lower() for keyword in superseding_keywords)
    
    def _is_contradicting(self, old_chunk: Dict, new_text: str) -> bool:
        """Check if documents contradict each other"""
        
        # Simple keyword-based contradiction detection
        # In production, use more sophisticated NLP
        old_text = old_chunk.get("content", "").lower()
        new_text_lower = new_text.lower()
        
        # Look for negation patterns
        contradiction_patterns = [
            ("must", "must not"),
            ("should", "should not"),
            ("allowed", "prohibited"),
            ("permitted", "restricted")
        ]
        
        for pattern1, pattern2 in contradiction_patterns:
            if (pattern1 in old_text and pattern2 in new_text_lower) or \
               (pattern2 in old_text and pattern1 in new_text_lower):
                return True
        
        return False
    
    def mark_superseded(
        self,
        chunk_id: str,
        superseded_by_id: str,
        reason: str
    ) -> Dict[str, Any]:
        """Mark a chunk as superseded"""
        return {
            "chunk_id": chunk_id,
            "is_superseded": True,
            "superseded_by": superseded_by_id,
            "supersession_reason": reason
        }
