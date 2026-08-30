"""
Dense Semantic Vector Retriever.
Satisfies AC-03 (Semantic search component of hybrid retrieval).
"""

from typing import List, Dict, Any, Optional
from config.settings import settings
from src.ingestion.indexer import VectorStoreIndexer
from src.core.logging import get_logger
from src.core.exceptions import RetrievalError

logger = get_logger("vector_retriever")


class VectorRetriever:
    """Semantic vector retriever querying the persisted Chroma index."""

    def __init__(self, indexer: Optional[VectorStoreIndexer] = None):
        self.indexer = indexer or VectorStoreIndexer()

    def query(
        self,
        query_text: str,
        top_k: int = 15,
        category_filter: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """Queries the vector database for semantically similar chunks."""
        where_filter = {"category": category_filter} if category_filter else None
        try:
            results = self.indexer.query(
                query_text=query_text,
                top_k=top_k,
                where_filter=where_filter
            )
            return results
        except Exception as e:
            raise RetrievalError(f"Vector search failed: {e}")
