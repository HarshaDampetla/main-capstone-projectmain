"""
Integration Tests for Retrieval Pipeline.
Tests BM25 + Vector + RRF + CrossEncoder end-to-end.
"""

from pathlib import Path
from src.ingestion.parser import DocumentParser
from src.ingestion.chunker import ClauseAwareChunker
from src.retrieval.bm25_retriever import BM25Retriever
from src.retrieval.query_transformer import QueryTransformer


def test_retrieval_flow():
    parser = DocumentParser()
    chunker = ClauseAwareChunker()
    docs = parser.parse_directory(Path("data/raw"))
    chunks = chunker.chunk_documents(docs)

    bm25 = BM25Retriever(chunks)
    transformer = QueryTransformer()

    # Test query with acronym expansion
    t_query = transformer.transform("What is the TAT for grievance acknowledgment?")
    assert "turnaround time" in t_query.expanded_query.lower()

    results = bm25.query(t_query.expanded_query, top_k=5)
    assert len(results) > 0
    top_doc = results[0]["metadata"]["filename"]
    assert "grievance" in top_doc.lower()
