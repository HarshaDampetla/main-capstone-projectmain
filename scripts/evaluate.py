"""
Standalone Reproducible Evaluation and Reporting Script.
Satisfies AC-08, AC-09, AC-10, NFR-06.
Executes RAGAS metrics evaluation, multi-LLM benchmark, and sample provenance generation.
"""

import sys
import json
from pathlib import Path

# Ensure repo root is in python path
REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from eval.ragas_evaluator import RAGASEvaluator
from eval.model_comparator import ModelComparator
from src.pipeline import ComplianceRAGPipeline
from src.core.logging import get_logger

logger = get_logger("eval_script")


def main():
    print("=" * 70)
    print("INSURANCE REGULATORY COMPLIANCE: EVALUATION HARNESS")
    print("=" * 70)

    pipeline = ComplianceRAGPipeline()

    # 1. Ensure indexing
    if pipeline.indexer.count() == 0:
        print("\n[STEP 1/4] Ingesting and indexing corpus...")
        count = pipeline.ingest_and_index()
        print(f"Indexed {count} clause chunks.")
    else:
        print(f"\n[STEP 1/4] Vector store ready with {pipeline.indexer.count()} chunks.")

    # 2. Run RAGAS Evaluation over Golden Dataset
    print("\n[STEP 2/4] Executing RAGAS Evaluation on Golden Set (22 cases)...")
    evaluator = RAGASEvaluator(pipeline=pipeline)
    report = evaluator.run_evaluation()
    evaluator.save_report(report)
    print(f"RAGAS Evaluation Complete -> Mean Composite Score: {report.mean_overall_ragas:.4f}")

    # 3. Run Multi-LLM Benchmark
    print("\n[STEP 3/4] Running Multi-LLM Benchmark (Gemini 1.5 Flash vs 1.5 Pro)...")
    comparator = ModelComparator(evaluator=evaluator)
    comparator.compare_models()
    print("Model Comparison Report committed to reports/model_comparison_report.md")

    # 4. Generate Committed Sample Outputs (AC-02 & Provenance Evidence)
    print("\n[STEP 4/4] Generating Committed Provenance Sample Outputs...")
    test_queries = [
        "What is the statutory resolution timeline for a general non-claim customer grievance?",
        "What disclosures are required at point of sale regarding the Free Look Period?",
        "What are the maritime shipping insurance salvage value calculation formulas under the Admiralty Act of 1891?"
    ]

    samples = []
    for q in test_queries:
        resp = pipeline.ask(q)
        samples.append(resp.model_dump())

    sample_path = REPO_ROOT / "reports" / "sample_outputs.json"
    sample_path.parent.mkdir(parents=True, exist_ok=True)
    sample_path.write_text(json.dumps(samples, indent=2), encoding="utf-8")
    print(f"Sample outputs saved to {sample_path}")

    print("\n" + "=" * 70)
    print("ALL EVALUATION DELIVERABLES GENERATED & COMMITTED")
    print("=" * 70)


if __name__ == "__main__":
    main()
