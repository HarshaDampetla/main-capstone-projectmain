"""Evaluation package: RAGAS metrics, multi-LLM comparator, and failure taxonomy analyzer."""
from eval.ragas_evaluator import RAGASEvaluator, RAGASMetricReport
from eval.model_comparator import ModelComparator
from eval.failure_analyzer import FailureAnalyzer

__all__ = [
    "RAGASEvaluator",
    "RAGASMetricReport",
    "ModelComparator",
    "FailureAnalyzer",
]
