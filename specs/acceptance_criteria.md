# Formal Acceptance Criteria Specifications
**Project:** Insurance Regulatory Compliance Assistant  
**Business Case ID:** AAIE_018_INS  
**Track:** Gen AI Core + RAG Engineering  

---

## 1. Functional Acceptance Criteria

| ID | Criterion Specification | Implementation Target | Verification Method |
| :--- | :--- | :--- | :--- |
| **AC-01** | Ingests a synthetic corpus of $\ge 30$ documents into a persisted vector index; ingestion is re-runnable and idempotent. | `src/ingestion/indexer.py`, `src/ingestion/chunker.py` | `tests/end_to_end/test_acceptance_criteria.py::test_ac_01_corpus_ingestion` |
| **AC-02** | User receives an answer grounded strictly in the corpus with $\ge 1$ clause-level citation (`document + section / clause id`) per answer. | `src/generation/generator.py`, `src/generation/schemas.py` | `tests/end_to_end/test_acceptance_criteria.py::test_ac_02_clause_citations` |
| **AC-03** | Retrieval combines lexical (BM25) and semantic search and fuses the two result sets via Reciprocal Rank Fusion (RRF). | `src/retrieval/bm25_retriever.py`, `src/retrieval/fusion.py` | `tests/end_to_end/test_acceptance_criteria.py::test_ac_03_hybrid_lexical_semantic_fusion` |
| **AC-04** | Retrieved candidates are reranked (Cross-Encoder) before the top-K is passed to the generator. | `src/retrieval/reranker.py` | `tests/end_to_end/test_acceptance_criteria.py::test_ac_04_reranker_stage` |
| **AC-05** | When corpus does not support an answer, the system abstains or flags low confidence rather than fabricating. | `src/generation/guardrails.py` | `tests/end_to_end/test_acceptance_criteria.py::test_ac_05_abstention_on_unsupported_queries` |
| **AC-06** | Answers returned as validated structured Pydantic object containing answer text, citations, applicable rule, timeline/threshold, required action, and confidence. | `src/generation/schemas.py` | `tests/end_to_end/test_acceptance_criteria.py::test_ac_06_structured_pydantic_output` |
| **AC-07** | Multi-part or ambiguous queries are transformed (rewrite / expansion / decomposition) before retrieval. | `src/retrieval/query_transformer.py` | `tests/end_to_end/test_acceptance_criteria.py::test_ac_07_query_transformation` |
| **AC-08** | A golden evaluation set of $\ge 20$ questions with reference answers / expected contexts is committed with a re-runnable scoring script. | `data/golden_eval_set.json`, `scripts/evaluate.py` | `tests/end_to_end/test_acceptance_criteria.py::test_ac_08_golden_evaluation_set_presence` |
| **AC-09** | RAGAS metrics (Context Precision, Recall, Faithfulness, Answer Relevancy) are computed and committed as a report artifact. | `eval/ragas_evaluator.py`, `reports/ragas_eval_report.json` | `tests/end_to_end/test_acceptance_criteria.py::test_ac_09_ragas_metrics_computation` |
| **AC-10** | At least two candidate LLMs are evaluated on the custom eval set and a comparison report is committed. | `eval/model_comparator.py`, `reports/model_comparison_report.md` | `tests/end_to_end/test_acceptance_criteria.py::test_ac_10_multi_model_comparison` |

---

## 2. Non-Functional Requirements (NFR)

| ID | Requirement Specification | Verification Evidence |
| :--- | :--- | :--- |
| **NFR-01** | Zero secrets committed; externalized configuration via `.env` with committed `.env.example`. | `.env.example`, `config/settings.py` |
| **NFR-02** | Pipeline and evaluation run end-to-end from a single documented command (`python scripts/run_all.py`). | `scripts/run_all.py`, `README.md` |
| **NFR-03** | 100% synthetic corpus; PII masked in all logs and outputs. | `src/core/logging.py`, `data/raw/` |
| **NFR-04** | Retrieval hyperparameters externalized in YAML/config files. | `config/rag_config.yaml`, `config/settings.py` |
| **NFR-05** | Bounded retries and graceful degradation on API failures. | `src/generation/generator.py` |
| **NFR-06** | Reproducible evaluation script committed to repository. | `scripts/evaluate.py`, `eval/` |
| **NFR-07** | Concept-level cost and latency documentation. | `docs/cost-latency-analysis.md` |
| **NFR-08** | Provenance tracking for all responses above abstention threshold. | `reports/sample_outputs.json`, `src/pipeline.py` |
