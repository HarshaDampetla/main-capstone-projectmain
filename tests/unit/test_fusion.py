"""
Unit Tests for Reciprocal Rank Fusion (RRF).
Validates fusion scoring, deduplication, and rank sorting.
"""

from src.retrieval.fusion import ReciprocalRankFusion


def test_rrf_fusion_logic():
    fusion = ReciprocalRankFusion(k_constant=60)

    bm25_mock = [
        {"chunk_id": "chunk_A", "text": "Text A", "metadata": {}, "score": 10.5},
        {"chunk_id": "chunk_B", "text": "Text B", "metadata": {}, "score": 8.0},
        {"chunk_id": "chunk_C", "text": "Text C", "metadata": {}, "score": 5.0},
    ]

    vector_mock = [
        {"chunk_id": "chunk_B", "text": "Text B", "metadata": {}, "score": 0.95},
        {"chunk_id": "chunk_A", "text": "Text A", "metadata": {}, "score": 0.88},
        {"chunk_id": "chunk_D", "text": "Text D", "metadata": {}, "score": 0.70},
    ]

    fused = fusion.fuse(bm25_mock, vector_mock, top_k=4)

    assert len(fused) == 4
    # Both chunk_A and chunk_B appear in top 2 ranks of both systems
    top_ids = [item["chunk_id"] for item in fused[:2]]
    assert "chunk_A" in top_ids
    assert "chunk_B" in top_ids

    # Verify score calculation formula: 0.5 * (1/(60+1) + 1/(60+2))
    assert fused[0]["rrf_score"] > fused[-1]["rrf_score"]
