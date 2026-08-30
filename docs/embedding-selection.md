# Embedding Model Selection & MTEB Rationale
**Selected Model:** `BAAI/bge-small-en-v1.5`  
**Evaluation Benchmark:** Massive Text Embedding Benchmark (MTEB) Retrieval Leaderboard  

---

## 1. Candidate Comparison Matrix

| Model | Embedding Dimensions | Model Size (MB) | MTEB Retrieval Avg | Latency per Chunk (CPU) | In-Process Memory Footprint |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **BAAI/bge-small-en-v1.5 (Selected)** | **384** | **133 MB** | **51.68** | **~8 ms** | **~250 MB** |
| `all-MiniLM-L6-v2` | 384 | 90 MB | 41.95 | ~6 ms | ~200 MB |
| `text-embedding-3-small` (Cloud) | 1536 | API-based | 62.30 | ~120 ms (Network) | 0 MB (Cloud-cost) |
| `BAAI/bge-large-en-v1.5` | 1024 | 1.34 GB | 54.29 | ~45 ms | ~2.1 GB |

---

## 2. Selection Rationale
1. **MTEB Retrieval Performance:** `bge-small-en-v1.5` delivers near top-tier retrieval performance (51.68) on dense search benchmarks, outperforming `all-MiniLM-L6-v2` by nearly 10 points.
2. **Compact Dimensionality (384):** 384 dimensions allow ultra-fast in-memory vector index lookups with ChromaDB without requiring heavy GPU acceleration or extensive RAM overhead.
3. **Local & Open-Source (Zero Cloud Dependency):** Satisfies the Open-Source & No-Docker stack constraint. Embeddings run entirely on CPU in Python.
