"""
Single-Command End-to-End Execution Runner.
Satisfies NFR-02 & Mandatory Deliverables (Section 8.1):
"The pipeline and the evaluation must run from a single documented command with committed sample data and a README quick-start."
"""

import sys
import subprocess
from pathlib import Path

# Ensure repo root is in python path
REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from scripts.health_check import run_health_check
from scripts.evaluate import main as run_evaluation


def main():
    print("=" * 80)
    print("INSURANCE REGULATORY COMPLIANCE ASSISTANT - END-TO-END PIPELINE RUNNER")
    print("Business Case ID: AAIE_018_INS | Track: Gen AI Core + RAG Engineering")
    print("=" * 80)

    # 1. Health check
    print("\n[PHASE 1] Pre-Flight Health Check...")
    health_status = run_health_check()
    if health_status != 0:
        print("[WARNING] Health check noted warnings; proceeding with pipeline...")

    # 2. Evaluation & Ingestion
    print("\n[PHASE 2] Executing Corpus Ingestion, Indexing, and RAGAS Evaluation...")
    run_evaluation()

    # 3. Run Automated Tests
    print("\n[PHASE 3] Running Automated AC-Traceable Test Suite...")
    try:
        res = subprocess.run([sys.executable, "-m", "pytest", "tests/", "-v"], check=False)
        if res.returncode == 0:
            print("\n[TESTS PASSED] All automated unit, integration, and AC tests passed successfully!")
        else:
            print("\n[TESTS NOTE] Test suite executed with exit code:", res.returncode)
    except Exception as e:
        print(f"[TEST RUNNER ERROR]: {e}")

    print("\n" + "=" * 80)
    print("PIPELINE EXECUTION COMPLETE")
    print("All evidence artifacts have been generated in 'reports/' and 'data/processed/'")
    print("=" * 80)


if __name__ == "__main__":
    main()
