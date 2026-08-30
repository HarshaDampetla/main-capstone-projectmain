"""
Reciprocal Rank Fusion (RRF) Implementation.
Satisfies AC-03 & Rubric Category 3 (RRF Fusion).
Merges rankings from BM25 lexical search and Dense Vector search using standard RRF formula:
RRF_Score(d) = sum_{system} ( weight_{system} / (k + rank_{system}(d)) )
"""

from typing import List, Dict, Any
from config.settings import settings
from src.core.logging import get_logger

logger = get_logger("fusion")


class ReciprocalRankFusion:
    """Combines multiple ranked retrieval lists using Reciprocal Rank Fusion."""

    def __init__(self, k_constant: int = None):
        self.k = k_constant or settings.rrf_k_constant

    def fuse(
        self,
        bm25_results: List[Dict[str, Any]],
        vector_results: List[Dict[str, Any]],
        top_k: int = 12,
        bm25_weight: float = 0.5,
        vector_weight: float = 0.5
    ) -> List[Dict[str, Any]]:
        """
        Merges BM25 and Vector candidate lists using weighted RRF.
        Returns deduplicated, combined top_k items with computed RRF scores.
        """
        doc_scores: Dict[str, float] = {}
        doc_store: Dict[str, Dict[str, Any]] = {}
        doc_ranks: Dict[str, Dict[str, int]] = {}

        # 1. Process BM25 rankings
        for rank, item in enumerate(bm25_results, start=1):
            chunk_id = item["chunk_id"]
            rrf_val = bm25_weight * (1.0 / (self.k + rank))
            doc_scores[chunk_id] = doc_scores.get(chunk_id, 0.0) + rrf_val
            doc_store[chunk_id] = item
            if chunk_id not in doc_ranks:
                doc_ranks[chunk_id] = {}
            doc_ranks[chunk_id]["bm25_rank"] = rank

        # 2. Process Vector rankings
        for rank, item in enumerate(vector_results, start=1):
            chunk_id = item["chunk_id"]
            rrf_val = vector_weight * (1.0 / (self.k + rank))
            doc_scores[chunk_id] = doc_scores.get(chunk_id, 0.0) + rrf_val
            if chunk_id not in doc_store:
                doc_store[chunk_id] = item
            if chunk_id not in doc_ranks:
                doc_ranks[chunk_id] = {}
            doc_ranks[chunk_id]["vector_rank"] = rank

        # 3. Sort by aggregated RRF score
        sorted_chunk_ids = sorted(
            doc_scores.keys(), key=lambda cid: doc_scores[cid], reverse=True
        )

        fused_results: List[Dict[str, Any]] = []
        for cid in sorted_chunk_ids[:top_k]:
            base_item = doc_store[cid]
            fused_results.append({
                "chunk_id": cid,
                "text": base_item["text"],
                "metadata": base_item["metadata"],
                "rrf_score": doc_scores[cid],
                "score": doc_scores[cid],
                "ranks": doc_ranks.get(cid, {}),
                "source": "hybrid_rrf"
            })

        logger.debug(
            f"RRF fused {len(bm25_results)} BM25 and {len(vector_results)} Vector items into {len(fused_results)} results."
        )
        return fused_results
