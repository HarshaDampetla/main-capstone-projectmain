# Concept-Level Cost and Latency Analysis
**Project:** Insurance Regulatory Compliance Assistant (AAIE_018_INS)  
**Standard Workload:** 1,000 Compliance Queries / Day  

---

## 1. Latency Profile for Representative Query

| Pipeline Stage | Component | Typical Latency (ms) | Notes |
| :--- | :--- | :---: | :--- |
| 1. Query Transformation | Regex & Acronym Expander | 2 ms | Local CPU |
| 2. Sparse Lexical Search | BM25Okapi Index | 8 ms | In-memory token scoring |
| 3. Dense Semantic Search | ChromaDB + BGE Embedder | 35 ms | Local PyTorch inference |
| 4. Hybrid Rank Fusion | Reciprocal Rank Fusion ($k=60$) | 3 ms | In-memory sorting |
| 5. Neural Reranking | CrossEncoder MiniLM-L6 | 85 ms | Local cross-attention |
| 6. Grounded LLM Generation | Gemini 1.5 Flash (API) | 950 ms | Cloud LLM inference |
| 7. Guardrail & Schema Validation | Pydantic Schema Validator | 2 ms | In-memory validation |
| **Total End-to-End Latency** | | **~1,085 ms (1.08s)** | **Sub-1.5s Response Time** |

---

## 2. Cost Analysis per 1,000 Queries

### Context Footprint:
- **Input Tokens per Query:** ~1,200 tokens (Query + Top-4 Reranked Clauses + Grounding Prompt)
- **Output Tokens per Query:** ~250 tokens (Structured JSON Compliance Response)

### Cost Computation (`gemini-1.5-flash`):
- Input Token Cost: $1,200 \times 1,000 \times \frac{\$0.075}{1,000,000} = \$0.090$
- Output Token Cost: $250 \times 1,000 \times \frac{\$0.30}{1,000,000} = \$0.075$
- **Total Cost per 1,000 Queries:** **~\$0.165 (Under 17 cents per 1,000 compliance answers)**
- **Local Infrastructure Cost:** **\$0.00** (Local CPU embeddings, BM25, and ChromaDB).
