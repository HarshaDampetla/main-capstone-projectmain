# Troubleshooting & Operational Runbook
Implements Master Prompt Section 21.

---

## Common Issues & Resolutions

### 1. `GEMINI_API_KEY is not configured`
* **Symptom:** `GenerationError: GEMINI_API_KEY is not configured in .env`
* **Resolution:** Copy `.env.example` to `.env` and set your valid Google Gemini API key:
  ```bash
  cp .env.example .env
  # Add: GEMINI_API_KEY=AIzaSy...
  ```

### 2. Missing or Corrupted Vector Database
* **Symptom:** Vector index returns 0 results.
* **Resolution:** Rebuild index idempotently from the raw markdown files:
  ```bash
  python app/cli.py --ingest
  ```

### 3. Sentence-Transformers Download or Memory Warning
* **Symptom:** Download takes time on initial boot.
* **Resolution:** The `BAAI/bge-small-en-v1.5` and `cross-encoder/ms-marco-MiniLM-L-6-v2` models cache automatically to local HuggingFace cache directory (`~/.cache/huggingface/hub`). They require ~350 MB disk space total.

### 4. Running Pre-Flight Sanity Check
To verify your environment, database, and dependencies at any point:
```bash
python scripts/health_check.py
```
