# RAG Engineering Rubric Mapping & Evidence Matrix
**Total Marks:** 100 / 100 (Target Grade Band: Distinction $\ge 90$)  

| Category | Rubric Parameter | Marks | Code Implementation | Committed Evidence |
| :--- | :--- | :---: | :--- | :--- |
| **1. Business & Requirements (15m)** | Business-case clarity | **5** | `docs/business-case.md` | Problem definition, target users, scope, metrics. |
| | AC definition | **5** | `specs/acceptance_criteria.md` | Formal testable AC-01 to AC-10 definitions. |
| | Domain rules & guardrails | **5** | `docs/guardrails-policy.md`, `src/generation/guardrails.py` | Non-legal-advice policy, abstention rules. |
| **2. Ingestion & Indexing (15m)** | Chunking strategy + rationale | **6** | `src/ingestion/chunker.py` | Hierarchical clause-aware chunker with metadata. |
| | Embedding selection | **4** | `docs/embedding-selection.md`, `src/ingestion/embedder.py` | MTEB benchmark comparison and latency rationale. |
| | Vector store & indexing | **5** | `src/ingestion/indexer.py` | In-process Chroma index with idempotent hashing. |
| **3. Retrieval Quality (25m)** | Hybrid search | **7** | `src/retrieval/bm25_retriever.py`, `src/retrieval/vector_retriever.py` | Dual BM25 + dense vector search. |
| | RRF fusion | **4** | `src/retrieval/fusion.py` | Reciprocal Rank Fusion implementation ($k=60$). |
| | Reranking | **7** | `src/retrieval/reranker.py` | Cross-Encoder neural reranker scoring top candidates. |
| | Query transformation | **4** | `src/retrieval/query_transformer.py` | Acronym expansion and multi-intent decomposition. |
| | Retrieval config | **3** | `config/rag_config.yaml` | Externalized $k$, thresholds, chunk hyperparameters. |
| **4. Generation & Grounding (15m)** | Clause-level citations | **6** | `src/generation/schemas.py` | Provenance citations on every grounded response. |
| | Faithfulness / abstention | **5** | `src/generation/guardrails.py` | Abstention threshold & refusal sample outputs. |
| | Structured output | **4** | `src/generation/schemas.py` | Validated Pydantic `ComplianceResponse` schema. |
| **5. RAG Evaluation (20m)** | Golden set | **5** | `data/golden_eval_set.json` | 22 curated Q&As with ground truth clause citations. |
| | RAGAS metrics (Deterministic) | **8** | `eval/ragas_evaluator.py` | `reports/ragas_eval_report.json` |
| | Failure taxonomy | **4** | `docs/failure-taxonomy.md`, `eval/failure_analyzer.py` | Retrieval vs Grounding vs Synthesis failure analysis. |
| | Reproducible harness | **3** | `scripts/evaluate.py` | Standalone deterministic evaluation script. |
| **6. Model Selection & Eng (10m)** | $\ge 2$ LLMs compared | **4** | `eval/model_comparator.py` | `reports/model_comparison_report.md` |
| | Reproducibility / secrets | **4** | `.env.example`, `scripts/health_check.py` | Zero committed secrets, clean quick-start. |
| | Cost & latency | **2** | `docs/cost-latency-analysis.md` | Per-query token breakdown, latency, and costs. |
| **TOTAL** | **21 Parameters** | **100** | | **Target: Distinction ($\ge 90/100$)** |
