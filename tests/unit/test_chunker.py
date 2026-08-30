"""
Unit Tests for Clause-Aware Document Chunker.
Validates hierarchical breadcrumbs, metadata tagging, and clause isolation.
"""

from pathlib import Path
from src.ingestion.parser import DocumentParser
from src.ingestion.chunker import ClauseAwareChunker


def test_parser_and_chunker_basic():
    parser = DocumentParser()
    test_file = Path("data/raw/REG_02_Grievance_Redressal_Timelines.md")
    if not test_file.exists():
        return

    doc = parser.parse_file(test_file)
    assert doc.doc_id == "REG-02-GRT-2024"
    assert len(doc.sections) >= 3

    chunker = ClauseAwareChunker()
    chunks = chunker.chunk_document(doc)

    assert len(chunks) >= 4
    # Check clause ID extraction
    clause_ids = [c.clause_id for c in chunks]
    assert "Clause 1.1" in clause_ids
    assert "Clause 2.1" in clause_ids

    # Check breadcrumb structure
    first_chunk = chunks[0]
    assert ">" in first_chunk.breadcrumb
    assert first_chunk.metadata["doc_id"] == "REG-02-GRT-2024"
    assert "chunk_id" in first_chunk.metadata
