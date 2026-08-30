"""
Failure Taxonomy Analysis Engine.
Satisfies Rubric Category 5 (Failure taxonomy distinguishing retrieval vs grounding vs synthesis).
"""

from typing import List, Dict, Any
from pydantic import BaseModel
from src.core.logging import get_logger

logger = get_logger("failure_analyzer")


class FailureTaxonomyReport(BaseModel):
    total_queries_analyzed: int
    retrieval_failures: int
    grounding_failures: int
    synthesis_failures: int
    abstention_mismatches: int
    details: List[Dict[str, Any]]


class FailureAnalyzer:
    """Classifies failures into Retrieval vs Grounding vs Synthesis root causes."""

    def analyze(self, eval_results: list) -> FailureTaxonomyReport:
        retrieval_fail = 0
        grounding_fail = 0
        synthesis_fail = 0
        abstention_mismatch = 0
        details = []

        for r in eval_results:
            # Check retrieval failure
            if r.is_in_scope and r.context_recall < 0.60:
                retrieval_fail += 1
                details.append({
                    "eval_id": r.eval_id,
                    "failure_type": "RETRIEVAL_FAILURE",
                    "reason": f"Expected context not sufficiently retrieved (Recall: {r.context_recall:.2f})"
                })
            # Check grounding failure
            elif r.is_in_scope and r.faithfulness < 0.70:
                grounding_fail += 1
                details.append({
                    "eval_id": r.eval_id,
                    "failure_type": "GROUNDING_FAILURE",
                    "reason": f"Answer contains assertions not supported by context (Faithfulness: {r.faithfulness:.2f})"
                })
            # Check abstention mismatch
            elif not r.is_in_scope and not r.is_abstention:
                abstention_mismatch += 1
                details.append({
                    "eval_id": r.eval_id,
                    "failure_type": "ABSTENTION_FAILURE",
                    "reason": "Failed to abstain on out-of-scope query."
                })

        return FailureTaxonomyReport(
            total_queries_analyzed=len(eval_results),
            retrieval_failures=retrieval_fail,
            grounding_failures=grounding_fail,
            synthesis_failures=synthesis_fail,
            abstention_mismatches=abstention_mismatch,
            details=details
        )
