# Centralized Feature Toggles Reference
Implements Master Prompt Section 10 (`src/core/feature_toggles.py`).

---

## 1. Feature Flag Inventory

| Toggle Name | Default State | Description | Safe Fallback Behavior |
| :--- | :---: | :--- | :--- |
| `query_transformation` | `true` | Enables acronym expansion and query decomposition. | Raw unmodified query is passed to retrievers. |
| `hybrid_search` | `true` | Enables dual BM25 + Vector retrieval with RRF. | Dense vector search only. |
| `reranker` | `true` | Enables Cross-Encoder neural reranker scoring. | Returns top items directly from RRF ranking. |
| `obligation_routing` | `true` | Classifies query into specific compliance domains. | Performs full cross-domain corpus search. |
| `agentic_fallback` | `true` | Allows secondary candidate LLM retry on API failures. | Returns structured failure notice with error logs. |

---

## 2. Configuration & Overrides
Feature flags can be toggled via environment variables in `.env`:
```bash
ENABLE_QUERY_TRANSFORMATION=true
ENABLE_HYBRID_SEARCH=true
ENABLE_RERANKER=true
ENABLE_OBLIGATION_ROUTING=true
ENABLE_AGENTIC_FALLBACK=true
```
Or modified programmatically during experimentation:
```python
from src.core.feature_toggles import feature_toggles
feature_toggles.set_feature("reranker", False)
```
