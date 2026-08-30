"""
Lexical Sparse Retriever using BM25Okapi.
Satisfies AC-03 (Lexical search component of hybrid retrieval).
"""

import re
from typing import List, Dict, Any, Optional
from config.settings import settings
from src.ingestion.chunker import DocumentChunk
from src.core.logging import get_logger
from src.core.exceptions import RetrievalError

logger = get_logger("bm25")


class BM25Retriever:
    """In-memory BM25 lexical retriever for exact regulatory terms and clause IDs."""

    def __init__(self, chunks: Optional[List[DocumentChunk]] = None):
        self.chunks: List[DocumentChunk] = []
        self._bm25 = None
        self._tokenized_corpus = []
        if chunks:
            self.index(chunks)

    @staticmethod
    def _tokenize(text: str) -> List[str]:
        """Tokenize text into lowercase alphanumeric tokens."""
        clean = re.sub(r"[^\w\s-]", " ", text.lower())
        tokens = [t.strip() for t in clean.split() if len(t.strip()) > 1]
        return tokens

    def index(self, chunks: List[DocumentChunk]):
        """Builds the BM25 index over the provided chunks."""
        if not chunks:
            logger.warning("No chunks provided for BM25 indexing.")
            return

        try:
            from rank_bm25 import BM25Okapi
            self.chunks = chunks
            self._tokenized_corpus = [
                self._tokenize(chunk.to_full_text()) for chunk in chunks
            ]
            self._bm25 = BM25Okapi(self._tokenized_corpus)
            logger.info(f"Built BM25 index over {len(chunks)} chunks.")
        except Exception as e:
            raise RetrievalError(f"Failed to build BM25 index: {e}")

    def query(self, query_text: str, top_k: int = 15) -> List[Dict[str, Any]]:
        """Searches BM25 index and returns top-k matching chunks with scores."""
        if not self._bm25 or not self.chunks:
            logger.warning("BM25 index is empty.")
            return []

        query_tokens = self._tokenize(query_text)
        if not query_tokens:
            return []

        doc_scores = self._bm25.get_scores(query_tokens)
        scored_indices = sorted(
            range(len(doc_scores)), key=lambda i: doc_scores[i], reverse=True
        )

        results = []
        for idx in scored_indices[:top_k]:
            score = float(doc_scores[idx])
            if score <= 0.0:
                continue
            chunk = self.chunks[idx]
            results.append({
                "chunk_id": chunk.chunk_id,
                "text": chunk.to_full_text(),
                "metadata": chunk.metadata,
                "score": score,
                "source": "bm25"
            })

        return results
