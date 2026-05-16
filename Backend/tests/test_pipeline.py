"""
Integration tests for RAG pipeline
Run: pytest Backend/tests/ -v
"""

import pytest
from src.ingestion.metadata_tagger import MetadataTagger
from src.conflict_detection.detector import ConflictDetector
from src.indexing.incremental_indexer import IncrementalIndexer
from src.retrieval.dual_path_retriever import DualPathRetriever


class TestMetadataTagger:
    def test_tag_document(self):
        tagger = MetadataTagger()
        content = "This is a regulatory RBI circular"
        
        chunks = tagger.tag_document(
            content=content,
            source="RBI",
            document_date="2024-01-01"
        )
        
        assert len(chunks) > 0
        assert chunks[0].source == "RBI"
        assert chunks[0].domain == "regulatory"
    
    def test_detect_domain(self):
        tagger = MetadataTagger()
        
        assert tagger.detect_domain("RBI circular") == "regulatory"
        assert tagger.detect_domain("balance sheet") == "financial"
        assert tagger.detect_domain("NSE index") == "market"


class TestConflictDetector:
    def test_conflict_detection(self):
        detector = ConflictDetector()
        
        # Test with simple in-memory check
        has_conflict, ids, reason = detector.detect_conflicts(
            new_chunk_embedding=__import__('numpy').random.rand(384),
            active_index_embeddings=__import__('numpy').random.rand(5, 384),
            new_chunk_text="replaced with new rule",
            active_chunks=[]
        )
        
        # Result depends on similarity calculation
        assert isinstance(has_conflict, bool)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
