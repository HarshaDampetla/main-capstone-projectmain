# Requirements Specification (AAIE_018_INS)
Extracted from Capstone Project Specification (Master Prompt Section 3).

---

## 1. Functional Requirements

| ID | Exact Meaning | Category | Priority | Source in PDF | Implementation Location | Test Location |
| :--- | :--- | :--- | :---: | :--- | :--- | :--- |
| **REQ-001** | Ingest synthetic corpus of $\ge 30$ documents into persisted index idempotently. | Ingestion | HIGH | Section 5.1 (AC-01) | `src/ingestion/indexer.py` | `tests/end_to_end/test_acceptance_criteria.py::test_ac_01_corpus_ingestion` |
| **REQ-002** | Return answers grounded in corpus with $\ge 1$ clause citation per answer. | Generation | HIGH | Section 5.1 (AC-02) | `src/generation/generator.py` | `tests/end_to_end/test_acceptance_criteria.py::test_ac_02_clause_citations` |
| **REQ-003** | Hybrid retrieval combining BM25 lexical + semantic search with RRF fusion. | Retrieval | HIGH | Section 5.1 (AC-03) | `src/retrieval/fusion.py` | `tests/end_to_end/test_acceptance_criteria.py::test_ac_03_hybrid_lexical_semantic_fusion` |
| **REQ-004** | Cross-Encoder neural reranking stage before generation. | Retrieval | HIGH | Section 5.1 (AC-04) | `src/retrieval/reranker.py` | `tests/end_to_end/test_acceptance_criteria.py::test_ac_04_reranker_stage` |
| **REQ-005** | Deterministic abstention on unsupported/out-of-scope queries. | Guardrails | HIGH | Section 5.1 (AC-05) | `src/generation/guardrails.py` | `tests/end_to_end/test_acceptance_criteria.py::test_ac_05_abstention_on_unsupported_queries` |
| **REQ-006** | Validated structured Pydantic output schema. | Generation | HIGH | Section 5.1 (AC-06) | `src/generation/schemas.py` | `tests/end_to_end/test_acceptance_criteria.py::test_ac_06_structured_pydantic_output` |
| **REQ-007** | Query transformation (rewrite / expansion / decomposition). | Retrieval | HIGH | Section 5.1 (AC-07) | `src/retrieval/query_transformer.py` | `tests/end_to_end/test_acceptance_criteria.py::test_ac_07_query_transformation` |
| **REQ-008** | Golden evaluation set of $\ge 20$ questions with reference answers. | Evaluation | HIGH | Section 5.1 (AC-08) | `data/golden_eval_set.json` | `tests/end_to_end/test_acceptance_criteria.py::test_ac_08_golden_evaluation_set_presence` |
| **REQ-009** | Compute and commit RAGAS metrics report artifact. | Evaluation | HIGH | Section 5.1 (AC-09) | `eval/ragas_evaluator.py` | `tests/end_to_end/test_acceptance_criteria.py::test_ac_09_ragas_metrics_computation` |
| **REQ-010** | Multi-LLM candidate comparison report committed. | Evaluation | HIGH | Section 5.1 (AC-10) | `eval/model_comparator.py` | `tests/end_to_end/test_acceptance_criteria.py::test_ac_10_multi_model_comparison` |

---

## 2. Non-Functional & Operational Requirements

| ID | Exact Meaning | Category | Priority | Source in PDF | Implementation Location |
| :--- | :--- | :--- | :---: | :--- | :--- |
| **REQ-011** | Zero secrets committed; configuration via `.env` and `.env.example`. | Security | HIGH | Section 5.2 (NFR-01) | `.env.example`, `config/settings.py` |
| **REQ-012** | Single-command execution runner. | DevOps | HIGH | Section 5.2 (NFR-02) | `scripts/run_all.py` |
| **REQ-013** | 100% synthetic data and PII-masked logging. | Privacy | HIGH | Section 5.2 (NFR-03) | `src/core/logging.py` |
| **REQ-014** | Externalized configuration for all retrieval hyperparameters. | Config | HIGH | Section 5.2 (NFR-04) | `config/rag_config.yaml` |
| **REQ-015** | Bounded retries and graceful fallback on API errors. | Reliability | HIGH | Section 5.2 (NFR-05) | `src/generation/generator.py` |
| **REQ-016** | Reproducible evaluation pipeline. | Evaluation | HIGH | Section 5.2 (NFR-06) | `scripts/evaluate.py` |
| **REQ-017** | Concept-level cost & latency documentation. | Cost/Perf | MEDIUM | Section 5.2 (NFR-07) | `docs/cost-latency-analysis.md` |
| **REQ-018** | Provenance tracking on all returned answers. | Governance | HIGH | Section 5.2 (NFR-08) | `reports/sample_outputs.json` |
