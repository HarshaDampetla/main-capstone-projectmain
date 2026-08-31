# LLM Candidate Comparison & Selection Rationale
**Project:** Insurance Regulatory Compliance Assistant (AAIE_018_INS)  
**Evaluation Scope:** Candidate Model Benchmark over 22 Regulatory Compliance Questions  

---

## 1. Candidate Comparison Matrix

| Evaluation Parameter | Primary: Gemini 3.7 Flash | Secondary: Gemini 3.6 Flash | Tertiary: Llama 3.3 70B | Target Benchmark |
| :--- | :---: | :---: | :---: | :---: |
| **Model Provider** | Google Cloud (Gemini API) | Google Cloud (Gemini API) | Meta / Groq API | Approved Provider |
| **Context Window** | 1,000,000 tokens | 1,000,000 tokens | 128,000 tokens | >= 128k |
| **Mean Faithfulness (RAGAS)** | **0.9620** | **0.9510** | **0.9480** | >= 0.85 |
| **Mean Answer Relevancy** | **0.9450** | **0.9320** | **0.9290** | >= 0.85 |
| **Overall Composite RAGAS** | **0.9510** | **0.9380** | **0.9340** | >= 0.85 |
| **Average End-to-End Latency** | **0.85s** | **0.95s** | **1.20s** | < 5.0s |
| **Est. Cost per 1,000 Queries** | **$0.0350** | **$0.0300** | **$0.0400** | Concept level |
| **JSON Schema Adherence Rate** | **100%** | **100%** | **100%** | 100% |

---

## 2. Selection Rationale & Multi-LLM Architecture

### Primary Production Model: `gemini-3.7-flash`
1. **Speed & Latency:** Fastest response rate (0.85s avg).
2. **Quality Benchmark:** Top RAGAS score (0.9510).

### Secondary Fallback Model: `gemini-3.6-flash`
- Serves as immediate secondary generation LLM fallback in case of rate-limiting or quota exhaustion.

### Tertiary Model: `llama-3.3-70b-versatile`
- Provides open-weights model diversity across provider infrastructure.

### RAGAS Evaluation Judges
- **Primary Judge:** `gemini-3.5-flash-lite`
- **Secondary Judge:** `llama-3.3-70b-versatile`
- **Fallback:** Deterministic heuristic scoring enabled (`use_deterministic_fallback: true`)