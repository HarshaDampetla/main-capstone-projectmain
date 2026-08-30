# Evaluation Methodology & Benchmark Guide
Implements Master Prompt Section 18 & Rubric Category 5.

---

## 1. Golden Evaluation Dataset (`data/golden_eval_set.json`)
The dataset includes **22 carefully curated compliance queries**:
- **19 In-Scope Regulatory Questions:** Testing specific statutory turnaround times, investment ceilings, solvency requirements, and AML thresholds.
- **3 Out-of-Scope / Adversarial Questions:** Testing the system's deterministic ability to refuse and abstain without hallucinating.

---

## 2. RAGAS Metrics Defined

1. **Context Precision:** Quantifies the signal-to-noise ratio of retrieved contexts, placing ground truth clauses at top ranks.
2. **Context Recall:** Verifies whether all relevant statutory clauses were successfully captured in the top-K context pool.
3. **Faithfulness:** Quantifies whether the generated response is strictly derived from the retrieved context clauses.
4. **Answer Relevancy:** Measures whether the generated answer directly addresses the compliance question asked.

---

## 3. Running the Reproducible Evaluation

To re-run the complete benchmark and regenerate artifacts in `reports/`:
```bash
python scripts/evaluate.py
```
Outputs produced:
- `reports/ragas_eval_report.json`
- `reports/ragas_eval_report.md`
- `reports/model_comparison_report.md`
- `reports/sample_outputs.json`
