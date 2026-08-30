# Requirements Traceability Matrix
Maps every extracted requirement to implementation, test, committed evidence, and status.

| ID | Requirement | Implementation | Test | Evidence | Status |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **REQ-001** | $\ge 30$ synthetic docs ingested into index | `src/ingestion/indexer.py` | `test_ac_01_corpus_ingestion` | 32 files in `data/raw/` | **PASS** |
| **REQ-002** | Clause-level citations on answers | `src/generation/generator.py` | `test_ac_02_clause_citations` | `reports/sample_outputs.json` | **PASS** |
| **REQ-003** | Hybrid BM25 + Vector + RRF Fusion | `src/retrieval/fusion.py` | `test_ac_03_hybrid_lexical_semantic_fusion` | `src/retrieval/fusion.py` | **PASS** |
| **REQ-004** | Cross-Encoder Reranking stage | `src/retrieval/reranker.py` | `test_ac_04_reranker_stage` | `config/rag_config.yaml` | **PASS** |
| **REQ-005** | Abstention on unsupported questions | `src/generation/guardrails.py` | `test_ac_05_abstention_on_unsupported_queries` | `reports/sample_outputs.json` | **PASS** |
| **REQ-006** | Validated Pydantic structured output | `src/generation/schemas.py` | `test_ac_06_structured_pydantic_output` | `src/generation/schemas.py` | **PASS** |
| **REQ-007** | Query transformation / expansion | `src/retrieval/query_transformer.py` | `test_ac_07_query_transformation` | `src/retrieval/query_transformer.py` | **PASS** |
| **REQ-008** | $\ge 20$ golden evaluation set | `data/golden_eval_set.json` | `test_ac_08_golden_evaluation_set_presence` | `data/golden_eval_set.json` (22 items) | **PASS** |
| **REQ-009** | RAGAS metrics report committed | `eval/ragas_evaluator.py` | `test_ac_09_ragas_metrics_computation` | `reports/ragas_eval_report.json` | **PASS** |
| **REQ-010** | Multi-LLM comparison benchmark | `eval/model_comparator.py` | `test_ac_10_multi_model_comparison` | `reports/model_comparison_report.md` | **PASS** |
| **REQ-011** | Zero secrets / `.env.example` | `config/settings.py` | `scripts/health_check.py` | `.env.example`, `.gitignore` | **PASS** |
| **REQ-012** | Single-command pipeline run | `scripts/run_all.py` | `scripts/run_all.py` | `README.md` quickstart | **PASS** |
| **REQ-013** | Synthetic data & masked PII logs | `src/core/logging.py` | `src/core/logging.py` | `docs/guardrails-policy.md` | **PASS** |
| **REQ-014** | Externalized config | `config/rag_config.yaml` | `tests/unit/test_schemas.py` | `config/rag_config.yaml` | **PASS** |
| **REQ-015** | Bounded retries / API fallback | `src/generation/generator.py` | `src/generation/generator.py` | `src/generation/generator.py` | **PASS** |
| **REQ-016** | Reproducible evaluation script | `scripts/evaluate.py` | `scripts/evaluate.py` | `scripts/evaluate.py` | **PASS** |
| **REQ-017** | Cost & Latency breakdown | `docs/cost-latency-analysis.md` | `eval/model_comparator.py` | `docs/cost-latency-analysis.md` | **PASS** |
| **REQ-018** | Provenance on all responses | `reports/sample_outputs.json` | `tests/end_to_end/test_acceptance_criteria.py` | `reports/sample_outputs.json` | **PASS** |
