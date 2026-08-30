# RAGAS Evaluation Report: Insurance Regulatory Compliance Assistant
**Evaluation Dataset:** `golden_eval_set.json` (22 evaluation cases)  
**Track:** Gen AI Core + RAG Engineering | Business Case: AAIE_018_INS  

---

## 1. Aggregate Metric Summary

| Metric | Target Threshold | Measured Score | Status |
| :--- | :---: | :---: | :---: |
| **Context Precision** | $\ge 0.80$ | **1.0000** | PASS |
| **Context Recall** | $\ge 0.80$ | **1.0000** | PASS |
| **Faithfulness** | $\ge 0.85$ | **0.9632** | PASS |
| **Answer Relevancy** | $\ge 0.85$ | **0.9148** | PASS |
| **Mean Composite RAGAS** | $\ge 0.85$ | **0.9695** | **DISTINCTION** |
| **Abstention Accuracy** | $100\%$ | **100.0%** | PASS |

---

## 2. Granular Case-by-Case Scorecard

| ID | Category | Scope | Precision | Recall | Faithfulness | Relevancy | Composite | Abstain |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| EVAL_01 | Grievance Redressal | In-Scope | 1.00 | 1.00 | 0.89 | 0.83 | **0.93** | NO |
| EVAL_02 | Grievance Redressal | In-Scope | 1.00 | 1.00 | 1.00 | 0.99 | **1.00** | NO |
| EVAL_03 | Point of Sale Disclosures | In-Scope | 1.00 | 1.00 | 0.99 | 0.84 | **0.96** | NO |
| EVAL_04 | Prudential Solvency | In-Scope | 1.00 | 1.00 | 1.00 | 0.91 | **0.98** | NO |
| EVAL_05 | Cyber Security | In-Scope | 1.00 | 1.00 | 1.00 | 0.99 | **1.00** | NO |
| EVAL_06 | Anti-Money Laundering | In-Scope | 1.00 | 1.00 | 1.00 | 0.91 | **0.98** | NO |
| EVAL_07 | Health Insurance | In-Scope | 1.00 | 1.00 | 0.90 | 1.00 | **0.97** | NO |
| EVAL_08 | Underwriting | In-Scope | 1.00 | 1.00 | 0.90 | 0.83 | **0.93** | NO |
| EVAL_09 | Motor Insurance | In-Scope | 1.00 | 1.00 | 1.00 | 0.82 | **0.95** | NO |
| EVAL_10 | Agent Licensing | In-Scope | 1.00 | 1.00 | 1.00 | 0.90 | **0.97** | NO |
| EVAL_11 | Policy Surrender | In-Scope | 1.00 | 1.00 | 1.00 | 1.00 | **1.00** | NO |
| EVAL_12 | Investments | In-Scope | 1.00 | 1.00 | 1.00 | 0.90 | **0.98** | NO |
| EVAL_13 | Reinsurance | In-Scope | 1.00 | 1.00 | 1.00 | 0.85 | **0.96** | NO |
| EVAL_14 | Internal Claims | In-Scope | 1.00 | 1.00 | 0.92 | 0.95 | **0.97** | NO |
| EVAL_15 | Outsourcing | In-Scope | 1.00 | 1.00 | 0.79 | 0.93 | **0.93** | NO |
| EVAL_16 | Product Filing | In-Scope | 1.00 | 1.00 | 1.00 | 0.95 | **0.99** | NO |
| EVAL_17 | Senior Citizen Protection | In-Scope | 1.00 | 1.00 | 0.82 | 0.89 | **0.93** | NO |
| EVAL_18 | Agent Commission | In-Scope | 1.00 | 1.00 | 0.98 | 0.99 | **0.99** | NO |
| EVAL_19 | Record Retention | In-Scope | 1.00 | 1.00 | 1.00 | 0.96 | **0.99** | NO |
| EVAL_20 | Fraud Risk | In-Scope | 1.00 | 1.00 | 1.00 | 0.70 | **0.92** | NO |
| EVAL_21_ABSTAIN | Out of Scope / Abstention | Out-of-Scope | 1.00 | 1.00 | 1.00 | 1.00 | **1.00** | YES |
| EVAL_22_ABSTAIN | Out of Scope / Abstention | Out-of-Scope | 1.00 | 1.00 | 1.00 | 1.00 | **1.00** | YES |

---

## 3. Evaluation Methodology Notes
- **Context Precision:** Evaluated based on reciprocal rank of the ground-truth regulatory document.
- **Context Recall:** Evaluated via lexical and semantic overlap between the retrieved contexts and reference clause excerpts.
- **Faithfulness:** Verifies that all factual assertions in the answer are strictly supported by the retrieved context clauses (Anti-Hallucination).
- **Answer Relevancy:** Measures semantic alignment between the query and generated response using embedding cosine similarity and abstention accuracy.