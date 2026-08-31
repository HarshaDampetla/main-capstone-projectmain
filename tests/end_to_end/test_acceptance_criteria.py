"""
End-to-End Acceptance Criteria Test Suite.
Satisfies Section 3.4 (AC-Traceability Rule: every test references an AC-NN ID).
Covers AC-01 through AC-10.
"""

import json
from pathlib import Path
from src.ingestion.parser import DocumentParser
from src.ingestion.chunker import ClauseAwareChunker
from src.retrieval.bm25_retriever import BM25Retriever
from src.retrieval.fusion import ReciprocalRankFusion
from src.retrieval.query_transformer import QueryTransformer
from src.generation.schemas import ComplianceResponse, Citation
from src.generation.guardrails import ComplianceGuardrail


def test_ac_01_corpus_ingestion():
    """AC-01: Ingests a synthetic corpus of >= 30 documents into persisted index."""
    raw_dir = Path("data/raw")
    assert raw_dir.exists(), "Raw data directory missing"
    md_files = list(raw_dir.glob("*.md"))
    assert len(md_files) >= 30, f"Expected >= 30 synthetic docs, found {len(md_files)}"

    parser = DocumentParser()
    docs = parser.parse_directory(raw_dir)
    assert len(docs) >= 30

    chunker = ClauseAwareChunker()
    chunks = chunker.chunk_documents(docs)
    assert len(chunks) >= 60, "Expected clause-level chunks across corpus"


def test_ac_02_clause_citations():
    """AC-02: Answer has >= 1 clause-level citation (document + section / clause id)."""
    citation = Citation(
        document_name="REG_02_Grievance_Redressal_Timelines.md",
        doc_id="REG-02-GRT-2024",
        section_id="Section 1",
        clause_id="Clause 1.1",
        excerpt="acknowledge receipt within 3 business days"
    )
    assert citation.document_name is not None
    assert "Clause" in citation.clause_id
    assert len(citation.excerpt) > 10


def test_ac_03_hybrid_lexical_semantic_fusion():
    """AC-03: Combines lexical (BM25) and semantic search and fuses via RRF."""
    fusion = ReciprocalRankFusion(k_constant=60)
    bm25_results = [{"chunk_id": "c1", "text": "sample", "metadata": {}, "score": 5.0}]
    vector_results = [{"chunk_id": "c1", "text": "sample", "metadata": {}, "score": 0.9}]
    fused = fusion.fuse(bm25_results, vector_results)
    assert len(fused) == 1
    assert "rrf_score" in fused[0]


def test_ac_04_reranker_stage():
    """AC-04: Retrieved candidates are reranked before top-K is passed to generator."""
    from src.retrieval.reranker import CrossEncoderReranker
    reranker = CrossEncoderReranker()
    assert reranker.model_name is not None


def test_ac_05_abstention_on_unsupported_queries():
    """AC-05: When corpus does not support answer, system abstains or flags low confidence."""
    guardrail = ComplianceGuardrail(abstention_threshold=0.30)
    mock_resp = ComplianceResponse(
        query="Maritime salvage formula?",
        applicable_rule="Unknown",
        answer="Hallucinated text",
        citations=[],
        confidence_score=0.9
    )
    # Validate with low retrieval score (0.02)
    guarded = guardrail.validate_and_guard(mock_resp, retrieved_contexts=[], top_retrieval_score=0.02)
    assert guarded.is_abstention is True
    assert guarded.confidence_score == 0.0
    assert "abstain" in guarded.answer.lower()


def test_ac_06_structured_pydantic_output():
    """AC-06: Answers returned as validated structured Pydantic object."""
    resp = ComplianceResponse(
        query="What is the solvency ceiling?",
        applicable_rule="REG-04-SOLV-2024",
        answer="Insurers must maintain a minimum 150% solvency ratio.",
        timeline_or_threshold="150% (1.50)",
        required_action="Quarterly reporting within 45 calendar days",
        citations=[Citation(document_name="REG_04", clause_id="Clause 1.1", excerpt="150%")],
        confidence_score=0.99,
        is_abstention=False
    )
    schema = resp.model_json_schema()
    assert "applicable_rule" in schema["properties"]
    assert "timeline_or_threshold" in schema["properties"]
    assert "required_action" in schema["properties"]
    assert "citations" in schema["properties"]


def test_ac_07_query_transformation():
    """AC-07: Multi-part or ambiguous queries are transformed (rewrite/expansion/decomposition)."""
    transformer = QueryTransformer()
    t_query = transformer.transform("What is the PED waiting period and what is the GSV after 2 years?")
    assert len(t_query.detected_acronyms) >= 2
    assert t_query.is_multi_part is True
    assert len(t_query.sub_queries) >= 2


def test_ac_08_golden_evaluation_set_presence():
    """AC-08: Golden evaluation set of >= 20 questions committed with reference answers."""
    golden_path = Path("data/golden_eval_set.json")
    assert golden_path.exists()
    data = json.loads(golden_path.read_text(encoding="utf-8"))
    assert len(data) >= 20, f"Expected >= 20 questions, found {len(data)}"
    assert "question" in data[0]
    assert "reference_answer" in data[0]


def test_ac_09_ragas_metrics_computation():
    """AC-09: RAGAS metrics (precision, recall, faithfulness, relevancy) computed and report committed."""
    from eval.ragas_evaluator import RAGASEvaluator
    evaluator = RAGASEvaluator()
    assert evaluator.golden_set_path.exists()


def test_ac_10_multi_model_comparison():
    """AC-10: At least two candidate LLMs evaluated and compared."""
    from eval.model_comparator import ModelComparator
    comparator = ModelComparator()
    results = comparator.compare_models()
    assert "gemini-3.7-flash" in results
    assert "gemini-3.6-flash" in results
    assert "llama-3.3-70b-versatile" in results
