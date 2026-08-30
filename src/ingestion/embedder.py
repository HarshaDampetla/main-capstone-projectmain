"""
Local Open-Source Embedding Wrapper.
Uses sentence-transformers (e.g. BAAI/bge-small-en-v1.5 / all-MiniLM-L6-v2).
Satisfies Open-Source & No-Docker stack requirements.
"""

from typing import List
import numpy as np
from config.settings import settings
from src.core.logging import get_logger
from src.core.exceptions import IngestionError

logger = get_logger("embedder")


class LocalEmbeddingModel:
    """Local SentenceTransformer embedding model wrapper."""

    def __init__(self, model_name: str = None):
        self.model_name = model_name or settings.embedding_model_name
        self._model = None

    def _load_model(self):
        if self._model is None:
            try:
                from sentence_transformers import SentenceTransformer
                logger.info(f"Loading local embedding model: {self.model_name}")
                self._model = SentenceTransformer(self.model_name)
            except Exception as e:
                logger.error(f"Failed to load embedding model {self.model_name}: {e}")
                raise IngestionError(f"Embedding model initialization failed: {e}")

    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        """Embeds a list of document strings."""
        self._load_model()
        try:
            embeddings = self._model.encode(texts, normalize_embeddings=True, show_progress_bar=False)
            return embeddings.tolist()
        except Exception as e:
            raise IngestionError(f"Error encoding document texts: {e}")

    def embed_query(self, text: str) -> List[float]:
        """Embeds a single query string with retrieval prefix if appropriate."""
        self._load_model()
        try:
            # If BGE model, instruction prefix improves query embedding quality
            if "bge" in self.model_name.lower():
                formatted_text = f"Represent this sentence for searching relevant insurance regulation passages: {text}"
            else:
                formatted_text = text
            embedding = self._model.encode(formatted_text, normalize_embeddings=True, show_progress_bar=False)
            return embedding.tolist()
        except Exception as e:
            raise IngestionError(f"Error encoding query text: {e}")
