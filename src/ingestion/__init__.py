"""Ingestion package: parsing, hierarchical chunking, embedding, and vector indexing."""
from src.ingestion.parser import DocumentParser, ParsedDocument
from src.ingestion.chunker import ClauseAwareChunker, DocumentChunk
from src.ingestion.embedder import LocalEmbeddingModel
from src.ingestion.indexer import VectorStoreIndexer

__all__ = [
    "DocumentParser",
    "ParsedDocument",
    "ClauseAwareChunker",
    "DocumentChunk",
    "LocalEmbeddingModel",
    "VectorStoreIndexer",
]
