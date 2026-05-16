"""Metadata tagger - stamps chunks with source, date, version, and domain"""

from typing import Dict, Any, List
from datetime import datetime
from dataclasses import dataclass, asdict
import uuid
from src.utils.logger import setup_logger

logger = setup_logger(__name__)


@dataclass
class ChunkMetadata:
    """Metadata for a document chunk"""
    chunk_id: str
    source: str
    source_url: str
    ingestion_date: str
    document_date: str
    version: str
    domain: str
    chunk_index: int
    total_chunks: int
    content_hash: str
    is_superseded: bool = False
    superseded_by: str = None


class MetadataTagger:
    """Tag documents with rich metadata"""
    
    def __init__(self):
        self.domain_mapping = {
            "regulatory": ["RBI", "SEBI", "circular", "guideline", "regulation"],
            "financial": ["balance sheet", "income", "asset", "liability", "ratio"],
            "market": ["index", "NSE", "BSE", "stock", "market report"]
        }
    
    def detect_domain(self, text: str) -> str:
        """Auto-detect domain based on content"""
        text_lower = text.lower()
        
        for domain, keywords in self.domain_mapping.items():
            if any(keyword in text_lower for keyword in keywords):
                return domain
        
        return "general"
    
    def tag_document(
        self,
        content: str,
        source: str,
        source_url: str = "",
        document_date: str = None,
        version: str = "1.0"
    ) -> List[ChunkMetadata]:
        """
        Tag document chunks with metadata
        
        Args:
            content: Document content
            source: Source name (e.g., "RBI", "SEBI", "Customer Data")
            source_url: Source URL
            document_date: Document creation date
            version: Document version
        
        Returns:
            List of tagged chunks
        """
        
        if document_date is None:
            document_date = datetime.now().isoformat()
        
        domain = self.detect_domain(content)
        
        # Split content into chunks (simple approach - improve with sentence chunking)
        chunk_size = 1000
        chunks = []
        
        for i in range(0, len(content), chunk_size):
            chunk_text = content[i:i + chunk_size]
            
            chunk = ChunkMetadata(
                chunk_id=str(uuid.uuid4()),
                source=source,
                source_url=source_url,
                ingestion_date=datetime.now().isoformat(),
                document_date=document_date,
                version=version,
                domain=domain,
                chunk_index=len(chunks),
                total_chunks=(len(content) + chunk_size - 1) // chunk_size,
                content_hash=hash(chunk_text).__str__()
            )
            chunks.append(chunk)
        
        logger.info(f"Tagged {len(chunks)} chunks from {source}")
        return chunks
    
    def get_metadata_dict(self, chunk: ChunkMetadata) -> Dict[str, Any]:
        """Convert chunk metadata to dictionary"""
        return asdict(chunk)
