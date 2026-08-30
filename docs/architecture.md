# System Architecture & Technical Design
**Project:** Insurance Regulatory Compliance Assistant (AAIE_018_INS)  

---

## 1. High-Level System Architecture

```
                               ┌─────────────────────────────────────────┐
                               │               User Query                │
                               └────────────────────┬────────────────────┘
                                                    │
                                                    ▼
                               ┌─────────────────────────────────────────┐
                               │  Query Transformation & Decomposition   │
                               │  (Acronym expansion & Sub-query split)  │
                               └────────────────────┬────────────────────┘
                                                    │
                                ┌───────────────────┴───────────────────┐
                                ▼                                       ▼
                  ┌───────────────────────────┐           ┌───────────────────────────┐
                  │    BM25 Lexical Search    │           │    Dense Vector Search    │
                  │   (Exact Codes/Terms)     │           │  (ChromaDB + BGE Embed)   │
                  └─────────────┬─────────────┘           └─────────────┬─────────────┘
                                │                                       │
                                └───────────────────┬───────────────────┘
                                                    ▼
                               ┌─────────────────────────────────────────┐
                               │      Reciprocal Rank Fusion (RRF)       │
                               │          RRF_Score = sum(1/(60+r))      │
                               └────────────────────┬────────────────────┘
                                                    │
                                                    ▼
                               ┌─────────────────────────────────────────┐
                               │       Cross-Encoder Neural Rerank       │
                               │   (ms-marco-MiniLM / BGE Reranker)      │
                               └────────────────────┬────────────────────┘
                                                    │ Top K Grounded Contexts
                                                    ▼
                               ┌─────────────────────────────────────────┐
                               │       Google Gemini 1.5 Flash           │
                               │      (Grounded Prompt + JSON Schema)    │
                               └────────────────────┬────────────────────┘
                                                    │
                                                    ▼
                               ┌─────────────────────────────────────────┐
                               │    Compliance Guardrail & Abstention    │
                               │  (Citation check, score threshold, non- │
                               │            advice disclaimer)           │
                               └────────────────────┬────────────────────┘
                                                    │
                                                    ▼
                               ┌─────────────────────────────────────────┐
                               │       Validated Structured Output       │
                               │          (ComplianceResponse)           │
                               └─────────────────────────────────────────┘
```

---

## 2. Ingestion & Indexing Architecture
1. **Document Parsing:** Markdown parser extracts frontmatter metadata (`doc_id`, `category`, `authority`, `effective_date`) and sections.
2. **Clause-Aware Chunking:** Regulations are split along discrete clause boundaries. Breadcrumbs (`[Document] > [Section] > [Clause]`) are prefixed to retain semantic context.
3. **Local Open-Source Embeddings:** Local SentenceTransformer model (`BAAI/bge-small-en-v1.5`) encodes passages into 384-dimensional normalized vectors.
4. **In-Process Vector Store:** ChromaDB persists vectors to `data/processed/chroma_db` with cosine similarity index. Content hashing ensures idempotent re-indexing.

---

## 3. Hybrid Retrieval & Reranking Flow
- **Dual Retrieval:** BM25 handles precise keyword lookups (e.g., *"14 calendar days"*, *"Section 4.1"*), while Chroma handles conceptual semantic similarity.
- **RRF Layer:** Reciprocal Rank Fusion aggregates the top-15 lexical and top-15 dense results into a unified top-12 candidate pool.
- **Cross-Encoder Reranker:** Evaluates full cross-attention between query and passage to eliminate false positives, producing the final top-4 grounded passages.

---

## 4. Grounding & Anti-Hallucination Guardrails
- **Abstention Gate:** If the top reranker score is below 0.30, the system deterministically triggers abstention rather than forwarding to the LLM.
- **Pydantic Validation:** The output is strictly constrained to the `ComplianceResponse` schema containing citations, applicable rule, timeline, and required action.
