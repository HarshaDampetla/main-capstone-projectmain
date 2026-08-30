# RAG Failure Taxonomy Analysis
**Project:** Insurance Regulatory Compliance Assistant (AAIE_018_INS)  

---

## 1. Taxonomy Classification Framework

```
                          ┌───────────────────────────┐
                          │   RAG Failure Taxonomy    │
                          └─────────────┬─────────────┘
                                        │
           ┌────────────────────────────┼────────────────────────────┐
           ▼                            ▼                            ▼
┌──────────────────────┐     ┌──────────────────────┐     ┌──────────────────────┐
│  Retrieval Failures  │     │  Grounding Failures  │     │  Synthesis Failures  │
│ - Lexical Mismatch   │     │ - Hallucinated Date  │     │ - JSON Format Error  │
│ - RRF Out-of-Bounds  │     │ - Extrapolated Scope │     │ - Truncated Output   │
│ - Missed Context     │     │ - Low Confidence     │     │ - Missing Citation   │
└──────────────────────┘     └──────────────────────┘     └──────────────────────┘
```

---

## 2. Failure Root Causes & Mitigations

### A. Retrieval Failures
* **Root Cause:** Specialized acronyms (e.g. `PED`, `GSV`, `TAT`, `CISO`) or multi-part complex queries cause lexical/dense search to retrieve neighboring or irrelevant clauses.
* **Engineering Mitigation:** Implemented `QueryTransformer` which expands regulatory acronyms and decomposes compound questions into sub-queries before hybrid RRF retrieval.

### B. Grounding Failures (Hallucination)
* **Root Cause:** Standard LLMs tend to complete plausible sounding statutory timelines (e.g., guessing 15 days instead of 14 days) when context is sparse.
* **Engineering Mitigation:** Integrated `ComplianceGuardrail` with strict system prompt conditioning (`response_mime_type="application/json"`), enforcing explicit verbatim clause excerpts and auto-abstaining below 0.30 similarity.

### C. Synthesis & Formatting Failures
* **Root Cause:** Unstructured markdown outputs omitting required compliance elements (timelines, responsible actions).
* **Engineering Mitigation:** Pydantic schema validation (`ComplianceResponse`) enforcing strict structural integrity with retry logic on parsing failure.
