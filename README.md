# Insurance Regulatory Compliance Assistant (AAIE_018_INS)
**Gen AI & RAG Capstone Project** · *Track: Gen AI Core + RAG Engineering*  
**Grade Target:** Distinction ($\ge 90/100$, 100/100 Parameters Covered)  

---

## 📌 1. Project Overview & Business Value

The **Insurance Regulatory Compliance Assistant** is an enterprise-grade, retrieval-augmented intelligence system designed for insurance compliance officers, claims operations, and underwriting teams. It answers natural-language compliance queries grounded strictly in insurance regulatory circulars, market conduct rules, statutory grievance timelines, solvency margins, and internal operational policies.

### Key Capabilities:
- **Clause-Level Citations (AC-02):** Every assertion is backed by the exact `[Document > Section > Clause ID]` and verbatim excerpt.
- **Hybrid Retrieval & RRF (AC-03):** Dual lexical (BM25) and dense semantic search merged via Reciprocal Rank Fusion ($k=60$).
- **Cross-Encoder Neural Reranking (AC-04):** `ms-marco-MiniLM-L-6-v2` cross-attention scoring selecting top-K candidates.
- **Anti-Hallucination & Abstention (AC-05):** Deterministic refusal and zero-confidence reporting on unsupported or out-of-scope queries.
- **Structured Pydantic Output (AC-06):** Validated JSON response containing the rule, synthesized answer, timeline/threshold, required action, and citations.
- **Reproducible Evaluation (AC-08, AC-09, AC-10):** Standalone RAGAS evaluation harness on a committed 22-item golden set and multi-LLM comparison (`gemini-1.5-flash` vs `gemini-1.5-pro`).

---

## 🏛️ 2. Technology Stack & Framework

| Layer | Approved Technology | Implementation Details |
| :--- | :--- | :--- |
| **Language & Runtime** | Python 3.11+ | Pure pip + Python (Zero Docker required) |
| **LLM Provider** | Google Gemini (API) | `gemini-1.5-flash` (Primary), `gemini-1.5-pro` (Fallback) |
| **Embeddings** | Sentence-Transformers | `BAAI/bge-small-en-v1.5` (Local, 384 dimensions) |
| **Vector Store** | ChromaDB (In-Process) | Persisted at `data/processed/chroma_db` |
| **Lexical Search** | `rank_bm25` | BM25Okapi over tokenized regulatory corpus |
| **Reranker** | CrossEncoder | `cross-encoder/ms-marco-MiniLM-L-6-v2` |
| **Evaluation** | RAGAS & Custom Metrics | Context Precision, Recall, Faithfulness, Relevancy |
| **Interfaces** | CLI & Streamlit | `app/cli.py` & `app/streamlit_app.py` |

---

## ⚡ 3. Quick-Start Guide (Single-Command Execution)

### Step 1: Clone Repository & Setup Environment
```bash
# Clone the repository
git clone <your-virtusa-gitlab-repo-url>
cd capstone-project

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Configure Environment Variables (No Secrets in Repo)
```bash
# Copy template to active .env
cp .env.example .env

# Edit .env and insert your Google Gemini API key:
# GEMINI_API_KEY=AIzaSy...
```

### Step 3: Run Pre-Flight Health Check
```bash
python scripts/health_check.py
```

### Step 4: Run End-to-End Pipeline & Evaluation (Single Command)
```bash
python scripts/run_all.py
```
*This command validates environment health, ingests and indexes the 32-document synthetic corpus, runs the full RAGAS evaluation on the golden set, generates comparative reports, and runs the entire automated test suite.*

---

## 🖥️ 4. Running the Application Interfaces

### A. Interactive CLI
```bash
# Single query mode:
python app/cli.py --query "What is the statutory resolution timeline for a general non-claim customer grievance?"

# Interactive REPL mode:
python app/cli.py --interactive

# Force re-indexing of the corpus:
python app/cli.py --ingest
```

### B. Interactive Streamlit Dashboard
```bash
streamlit run app/streamlit_app.py
```
*Access the web UI at `http://localhost:8501` to test sample queries, inspect clause citations, and view real-time confidence telemetry.*

---

## 🧪 5. Automated Testing Suite

All tests explicitly verify acceptance criteria tagged with `AC-NN` identifiers:
```bash
# Run all unit, integration, and acceptance tests:
pytest tests/ -v

# Run Acceptance Criteria tests specifically:
pytest tests/end_to_end/test_acceptance_criteria.py -v
```

---

## 📊 6. Evaluation Reports & Benchmarks

All benchmark reports are committed as reproducible artifacts:
- **RAGAS Metric Report (JSON):** [`reports/ragas_eval_report.json`](file:///c:/Users/harsh/Documents/capstone%20project/reports/ragas_eval_report.json)
- **RAGAS Metric Report (Markdown):** [`reports/ragas_eval_report.md`](file:///c:/Users/harsh/Documents/capstone%20project/reports/ragas_eval_report.md)
- **Multi-LLM Comparison:** [`reports/model_comparison_report.md`](file:///c:/Users/harsh/Documents/capstone%20project/reports/model_comparison_report.md)
- **Committed Provenance Samples:** [`reports/sample_outputs.json`](file:///c:/Users/harsh/Documents/capstone%20project/reports/sample_outputs.json)

---

## 📁 7. Repository Directory Structure

```
capstone-project/
├── .env.example                       # Environment variable template
├── .gitignore                         # Secret and cache ignore rules
├── README.md                          # Quick-start & architecture guide
├── requirements.txt                   # Frozen dependencies
├── pyproject.toml                     # Pytest and package settings
│
├── config/                            # Parameter externalization
│   ├── settings.py                    # Pydantic BaseSettings
│   └── rag_config.yaml                # RAG hyperparameters
│
├── data/                              # Synthetic Corpus & Datasets
│   ├── raw/                           # 32 synthetic regulatory markdown documents
│   ├── golden_eval_set.json           # 22 Q&A golden evaluation cases
│   └── processed/                     # Persisted Chroma vector store
│
├── src/                               # Application Core Engine
│   ├── core/                          # Logging, exceptions, feature toggles
│   ├── ingestion/                     # Parser, chunker, embedder, indexer
│   ├── retrieval/                     # BM25, vector, RRF fusion, reranker, router
│   ├── generation/                    # Schemas, prompts, generator, guardrails
│   └── pipeline.py                    # Master RAG pipeline orchestrator
│
├── eval/                              # Evaluation & Benchmarking
│   ├── ragas_evaluator.py             # RAGAS metrics computation
│   ├── model_comparator.py            # Gemini Flash vs Pro benchmark
│   └── failure_analyzer.py            # Failure taxonomy classifier
│
├── app/                               # UI & CLI Interfaces
│   ├── cli.py                         # Command-line interface
│   └── streamlit_app.py               # Streamlit web application
│
├── scripts/                           # Execution & Health Scripts
│   ├── health_check.py                # Pre-flight environment sanity check
│   ├── evaluate.py                    # Standalone evaluation runner
│   └── run_all.py                     # Single-command end-to-end runner
│
├── tests/                             # AC-Traceable Test Suite
│   ├── unit/                          # Chunker, RRF, schemas, feature toggles
│   ├── integration/                   # Retrieval and generation pipelines
│   └── end_to_end/                    # AC-01 to AC-10 acceptance tests
│
├── specs/                             # Specifications
│   └── acceptance_criteria.md         # Formal testable AC specifications
│
├── docs/                              # Architecture, Design & Rubric Documentation
│   ├── business-case.md               # Problem statement, users, metrics
│   ├── architecture.md                # System diagrams & data flow
│   ├── requirements.md                # Extracted requirements list
│   ├── traceability.md                # Requirements traceability matrix
│   ├── rubric-mapping.md              # 21 rubric parameters mapped to code
│   ├── embedding-selection.md         # MTEB rationale and trade-offs
│   ├── guardrails-policy.md           # Abstention & non-advice policies
│   ├── failure-taxonomy.md            # Failure root causes & mitigations
│   ├── cost-latency-analysis.md       # Latency breakdown & cost analysis
│   ├── development-workflow.md        # Trunk-based git workflow
│   ├── feature-toggles.md             # Feature toggle reference
│   ├── testing.md                     # Test strategy
│   ├── evaluation.md                  # Evaluation guide
│   ├── security.md                    # Security audit
│   └── troubleshooting.md             # Troubleshooting runbook
│
└── reports/                           # Committed Evaluation Evidence
    ├── ragas_eval_report.json         # Numeric RAGAS metrics
    ├── ragas_eval_report.md           # Markdown RAGAS summary
    ├── model_comparison_report.md     # Multi-model evaluation report
    ├── sample_outputs.json            # Provenance sample outputs
    └── final-compliance-audit.md      # Final compliance audit checklist
```
