# Testing Strategy & Automated Test Plan
Implements Master Prompt Section 13 & AC-Traceability Rules.

---

## 1. Test Suite Organization

```
tests/
├── unit/
│   ├── test_chunker.py            # Chunker metadata, clause boundaries, breadcrumbs
│   ├── test_fusion.py             # RRF scoring formula & deduplication
│   ├── test_schemas.py            # Pydantic schema validation & JSON serialization
│   └── test_feature_toggles.py    # Runtime toggle states & safe fallbacks
├── integration/
│   └── test_retrieval_pipeline.py # End-to-end BM25 + Vector + Query Transformation
└── end_to_end/
    └── test_acceptance_criteria.py# Acceptance Criteria validation (AC-01 through AC-10)
```

---

## 2. Executing Automated Tests

### Run all tests:
```bash
pytest tests/ -v
```

### Run specific acceptance criteria tests:
```bash
pytest tests/end_to_end/test_acceptance_criteria.py -v
```
