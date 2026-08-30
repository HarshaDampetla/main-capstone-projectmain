# Security, Privacy & Secret Protection Audit
Implements Master Prompt Section 12 & NFR-01, NFR-03.

---

## 1. Secret Protection & API Key Management
- **Zero Secrets in Git:** No API keys, credentials, or secrets are hardcoded in source files or documentation.
- **Environment Isolation:** Keys are loaded via `.env` through Pydantic BaseSettings (`config/settings.py`). `.env` is permanently excluded via `.gitignore`.
- **Committed Template:** A clean `.env.example` provides default configuration keys without exposing credentials.

---

## 2. Privacy & PII Sanitization
- **100% Synthetic Data:** All policy numbers, names, and regulatory references in `data/raw/` are synthetic analogues.
- **Logging Sanitizer:** `src/core/logging.py` implements regex sanitizers to mask emails, phone numbers, and API tokens before writing to log streams.

---

## 3. Dependency & Infrastructure Security
- **No External Database / No Docker:** ChromaDB and BM25 run fully in-process without exposed network ports.
- **Input Sanitization:** User queries are sanitized against injection attacks and length-capped prior to retrieval and LLM prompt construction.
