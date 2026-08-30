# Business Case: Insurance Regulatory Compliance Assistant
**Business Case ID:** AAIE_018_INS  
**Domain:** Insurance — Regulatory Compliance & Market Conduct  
**Track:** Gen AI Core + RAG Engineering  

---

## 1. Executive Summary & Problem Definition
In the insurance industry, compliance officers, claims underwriters, and product managers must constantly navigate complex, evolving regulatory frameworks (such as IRDAI market conduct rules, statutory grievance resolution SLAs, solvency margins, cyber incident mandates, and point-of-sale disclosures).

Manual compliance checks are slow, error-prone, and expose insurers to multi-million rupee statutory fines and license suspensions. Conversely, generic generative AI systems suffer from hallucinations, lack exact clause-level citations, and fabricate timelines.

The **Insurance Regulatory Compliance Assistant** is an enterprise-grade Retrieval-Augmented Generation (RAG) system engineered to provide provably grounded answers, exact clause citations (`[Document > Section > Clause ID]`), statutory timeline extraction, and deterministic abstention on unsupported queries.

---

## 2. Target Users & Personas
1. **Compliance Officers:** Verify mandatory reporting timelines, filing procedures, and anti-money laundering (AML) thresholds.
2. **Claims Adjudicators & TPAs:** Look up cashless pre-authorization SLAs and motor third-party surveyor deputation rules.
3. **Product & Sales Underwriters:** Ensure point-of-sale disclosures, Free Look periods, and agent commission caps comply with regulatory ceilings.

---

## 3. Corpus Description & Scope
The knowledge base comprises **32 synthetic regulatory analogues and internal compliance policies** (`data/raw/`):
- **Statutory Regulations (REG-01 to REG-20):** Market conduct, grievance timelines, POS disclosures, solvency margins, investment prudential limits, cyber security frameworks, health portability, and corporate governance.
- **Internal Operating Policies (POL-01 to POL-12):** Claims TAT, underwriting authority matrices, vulnerability protection, and record retention schedules.

---

## 4. Domain Guardrails & Non-Advice Policy
- **Strict Grounding:** Responses are strictly conditioned on retrieved regulatory excerpts.
- **Mandatory Abstention:** If a query is outside the corpus or retrieval confidence is below 0.30, the system must refuse to answer.
- **Statutory Disclaimer:** Every output includes a non-legal-advice disclaimer: *"Regulatory compliance guidance generated from internal knowledge base. Does not constitute formal legal advice."*

---

## 5. Success Metrics & Key Performance Indicators
- **RAGAS Faithfulness:** $\ge 0.90$ (Zero hallucination).
- **RAGAS Answer Relevancy:** $\ge 0.90$.
- **Citation Provenance Rate:** $100\%$ on non-abstaining answers.
- **Abstention Accuracy:** $100\%$ on out-of-scope/adversarial queries.
- **End-to-End Latency:** $< 2.0\text{ seconds}$ per query on `gemini-1.5-flash`.
