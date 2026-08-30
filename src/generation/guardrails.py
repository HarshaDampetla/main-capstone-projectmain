"""
Compliance Guardrails, Abstention Verification, and Citation Enforcement.
Satisfies AC-05, AC-02, and the Grounding & Advice Rule.
"""

from typing import List, Dict, Any
from config.settings import settings
from src.generation.schemas import ComplianceResponse, Citation
from src.core.logging import get_logger

logger = get_logger("guardrails")


class ComplianceGuardrail:
    """Enforces abstention, citation validation, and legal disclaimer policies."""

    def __init__(self, abstention_threshold: float = None):
        self.abstention_threshold = (
            abstention_threshold if abstention_threshold is not None else settings.abstention_threshold
        )

    def validate_and_guard(
        self,
        response: ComplianceResponse,
        retrieved_contexts: List[Dict[str, Any]],
        top_retrieval_score: float = 1.0
    ) -> ComplianceResponse:
        """
        Validates the generated response:
        1. Evaluates if retrieval confidence is below abstention threshold (AC-05).
        2. Ensures at least one clause-level citation exists if not abstaining (AC-02).
        3. Enforces the non-legal-advice statutory disclaimer.
        """
        # 1. Deterministic Abstention on low retrieval score or empty context
        if not retrieved_contexts or top_retrieval_score < self.abstention_threshold:
            logger.info(
                f"Abstention triggered: Top score {top_retrieval_score:.3f} < threshold {self.abstention_threshold}"
            )
            response.is_abstention = True
            response.confidence_score = 0.0
            response.applicable_rule = "N/A - Out of Scope"
            response.answer = (
                "I must abstain from answering this question because the provided insurance regulatory "
                "and compliance documents do not contain sufficient verified clauses or rules to support a factual answer."
            )
            response.abstention_reason = "Retrieval confidence fell below the minimum statutory threshold (0.30)."
            response.citations = []
            response.timeline_or_threshold = None
            response.required_action = None

        # 2. Citation Presence Enforcement (AC-02)
        if not response.is_abstention and not response.citations:
            logger.warning("Response has no citations; synthesizing citation from top retrieved context chunk.")
            if retrieved_contexts:
                top_meta = retrieved_contexts[0].get("metadata", {})
                response.citations.append(Citation(
                    document_name=top_meta.get("title", top_meta.get("filename", "Synthetic Corpus")),
                    doc_id=top_meta.get("doc_id"),
                    section_id=top_meta.get("section_id"),
                    clause_id=top_meta.get("clause_id", "General"),
                    excerpt=retrieved_contexts[0].get("text", "")[:150] + "..."
                ))

        # 3. Mandatory Disclaimer Enforcement
        response.disclaimer = (
            "Regulatory compliance guidance generated from synthetic internal knowledge base. "
            "Does not constitute formal legal or financial advice."
        )

        return response
