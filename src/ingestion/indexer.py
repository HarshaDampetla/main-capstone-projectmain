"""
Vector Store Indexer (ChromaDB In-Process).
Satisfies AC-01 (Persisted, Re-runnable, Idempotent).
"""

from pathlib import Path
from typing import List, Dict, Any, Optional
from config.settings import settings
from src.ingestion.chunker import DocumentChunk
from src.ingestion.embedder import LocalEmbeddingModel
from src.core.logging import get_logger
from src.core.exceptions import IngestionError

logger = get_logger("indexer")


class VectorStoreIndexer:
    """Manages in-process, persisted Chroma vector database index."""

    COLLECTION_NAME = "insurance_regulatory_compliance"

    def __init__(
        self,
        persist_dir: Optional[str] = None,
        embedder: Optional[LocalEmbeddingModel] = None
    ):
        self.persist_dir = Path(persist_dir or settings.vector_db_dir)
        self.persist_dir.mkdir(parents=True, exist_ok=True)
        self.embedder = embedder or LocalEmbeddingModel()
        self._client = None
        self._collection = None

    def _get_collection(self):
        if self._collection is None:
            try:
                import chromadb
                from chromadb.config import Settings as ChromaSettings

                self._client = chromadb.PersistentClient(
                    path=str(self.persist_dir),
                    settings=ChromaSettings(anonymized_telemetry=False)
                )
                self._collection = self._client.get_or_create_collection(
                    name=self.COLLECTION_NAME,
                    metadata={"hnsw:space": "cosine"}
                )
            except Exception as e:
                raise IngestionError(f"Failed to initialize ChromaDB collection: {e}")
        return self._collection

    def index_chunks(self, chunks: List[DocumentChunk], batch_size: int = 64) -> int:
        """
        Idempotently upserts document chunks into persisted Chroma vector store.
        Returns the count of indexed items.
        """
        if not chunks:
            logger.warning("No chunks provided for indexing.")
            return 0

        collection = self._get_collection()

        ids = [c.chunk_id for c in chunks]
        documents = [c.to_full_text() for c in chunks]
        metadatas = [c.metadata for c in chunks]

        # Compute embeddings via local model
        logger.info(f"Generating embeddings for {len(chunks)} chunks...")
        embeddings = self.embedder.embed_documents(documents)

        # Batch upsert for idempotency
        total = len(chunks)
        for i in range(0, total, batch_size):
            end_idx = min(i + batch_size, total)
            collection.upsert(
                ids=ids[i:end_idx],
                embeddings=embeddings[i:end_idx],
                documents=documents[i:end_idx],
                metadatas=metadatas[i:end_idx]
            )

        logger.info(f"Successfully indexed {total} chunks into Chroma collection '{self.COLLECTION_NAME}' (Directory: {self.persist_dir})")
        return total

    def count(self) -> int:
        """Returns the total number of indexed vectors."""
        collection = self._get_collection()
        return collection.count()

    def query(
        self,
        query_text: str,
        top_k: int = 15,
        where_filter: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Executes vector similarity search and returns ranked chunks."""
        collection = self._get_collection()
        query_embedding = self.embedder.embed_query(query_text)

        kwargs = {
            "query_embeddings": [query_embedding],
            "n_results": min(top_k, max(1, collection.count())),
            "include": ["documents", "metadatas", "distances"]
        }
        if where_filter:
            kwargs["where"] = where_filter

        results = collection.query(**kwargs)

        retrieved_items = []
        if results and "ids" in results and results["ids"]:
            ids = results["ids"][0]
            docs = results["documents"][0]
            metas = results["metadatas"][0]
            distances = results["distances"][0]

            for doc_id, doc_text, meta, dist in zip(ids, docs, metas, distances):
                # Cosine distance to similarity score
                similarity = 1.0 - max(0.0, float(dist))
                retrieved_items.append({
                    "chunk_id": doc_id,
                    "text": doc_text,
                    "metadata": meta,
                    "score": similarity,
                    "source": "vector"
                })

        return retrieved_items
