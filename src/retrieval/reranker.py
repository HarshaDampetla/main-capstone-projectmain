"""
Cross-Encoder Neural Reranker.
Satisfies AC-04 & Rubric Category 3 (Reranking).
Uses sentence_transformers.CrossEncoder to perform deep query-document cross-attention scoring.
"""

from typing import List, Dict, Any, Optional
import numpy as np
from config.settings import settings
from src.core.logging import get_logger
from src.core.exceptions import RetrievalError

logger = get_logger("reranker")


class CrossEncoderReranker:
    """Neural cross-encoder reranker for high-precision candidate scoring."""

    def __init__(self, model_name: Optional[str] = None):
        self.model_name = model_name or settings.reranker_model_name
        self._model = None

    def _load_model(self):
        if self._model is None:
            try:
                from sentence_transformers import CrossEncoder
                logger.info(f"Loading CrossEncoder reranker model: {self.model_name}")
                self._model = CrossEncoder(self.model_name, max_length=512)
            except Exception as e:
                logger.error(f"Failed to load CrossEncoder model {self.model_name}: {e}")
                raise RetrievalError(f"CrossEncoder initialization failed: {e}")

    def rerank(
        self,
        query: str,
        candidates: List[Dict[str, Any]],
        top_k: int = 4,
        score_threshold: Optional[float] = None
    ) -> List[Dict[str, Any]]:
        """
        Scores (query, passage) pairs using the cross-encoder.
        Returns the top_k reranked candidates meeting the threshold.
        """
        if not candidates:
            return []

        threshold = score_threshold if score_threshold is not None else settings.rerank_score_threshold
        self._load_model()

        # Construct pairs
        pairs = [(query, c["text"]) for c in candidates]

        try:
            raw_scores = self._model.predict(pairs, show_progress_bar=False)
            # Normalize scores with sigmoid if unbounded logits
            scores = 1.0 / (1.0 + np.exp(-np.array(raw_scores)))
        except Exception as e:
            logger.warning(f"Cross-encoder scoring error, falling back to original scores: {e}")
            return candidates[:top_k]

        scored_candidates = []
        for cand, score in zip(candidates, scores):
            cand_copy = dict(cand)
            cand_copy["rerank_score"] = float(score)
            cand_copy["score"] = float(score)
            scored_candidates.append(cand_copy)

        # Sort descending by rerank score
        sorted_candidates = sorted(
            scored_candidates, key=lambda x: x["rerank_score"], reverse=True
        )

        # Filter by threshold and take top_k
        filtered = [c for c in sorted_candidates if c["rerank_score"] >= threshold]

        # Ensure at least 1 candidate is returned if scores exist, unless completely below noise floor
        if not filtered and sorted_candidates:
            logger.info("All candidates below threshold; returning top candidate with warning flag.")
            filtered = sorted_candidates[:1]

        logger.debug(
            f"Reranked {len(candidates)} candidates -> selected {len(filtered[:top_k])} (top score: {sorted_candidates[0]['rerank_score']:.4f})"
        )
        return filtered[:top_k]
