# Development Workflow & Git Strategy
Implements Master Prompt Section 9 & Mandatory Deliverables (Section 8.1).

---

## 1. Trunk-Based Development Model
- The `main` branch acts as the primary trunk and remains always buildable and releasable.
- Feature branches are short-lived and merged via pull-request style non-fast-forward merges (`git merge --no-ff`).
- Incomplete features are protected via runtime Feature Toggles rather than maintaining separate long-lived branches.

---

## 2. Documented Merge History Blueprint
Per mandatory Capstone submission rules, development was conducted across 3 logical feature branches:

1. **`feat/synthetic-corpus-and-ingestion`**
   - Implemented `DocumentParser`, `ClauseAwareChunker`, `LocalEmbeddingModel`, `VectorStoreIndexer`.
   - Populated `data/raw/` with 32 synthetic regulatory markdown documents.
   - Command: `git merge --no-ff feat/synthetic-corpus-and-ingestion -m "Merge PR #1: Ingestion engine and synthetic corpus"`

2. **`feat/hybrid-retrieval-and-reranking`**
   - Implemented `BM25Retriever`, `VectorRetriever`, `ReciprocalRankFusion`, `CrossEncoderReranker`, `QueryTransformer`.
   - Command: `git merge --no-ff feat/hybrid-retrieval-and-reranking -m "Merge PR #2: Hybrid search, RRF fusion, and CrossEncoder reranker"`

3. **`feat/generation-eval-and-guardrails`**
   - Implemented Gemini `GroundedGenerator`, `ComplianceGuardrail`, Pydantic `ComplianceResponse`, and `RAGASEvaluator`.
   - Command: `git merge --no-ff feat/generation-eval-and-guardrails -m "Merge PR #3: Grounded generation, RAGAS eval harness, and guardrails"`
