"""
Validated Structured Output Schemas.
Satisfies AC-06 (Pydantic models for Answer, Citations, Rule, Threshold/Timeline, Action, Confidence).
"""

from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field


class Citation(BaseModel):
    """Clause-level citation with exact provenance excerpt (AC-02, AC-06)."""
    document_name: str = Field(description="Title or filename of the regulatory or policy document")
    doc_id: Optional[str] = Field(default=None, description="Document ID code, e.g., 'REG-02-GRT-2024'")
    section_id: Optional[str] = Field(default=None, description="Section heading or number, e.g., 'Section 2'")
    clause_id: str = Field(description="Exact clause identifier, e.g., 'Clause 2.1'")
    excerpt: str = Field(description="Verbatim excerpt from the clause providing evidence for the statement")


class ComplianceResponse(BaseModel):
    """
    Validated structured compliance response object (AC-06).
    Contains full regulatory breakdown, clause citations, and abstention metadata.
    """
    query: str = Field(description="The user's original compliance question")
    applicable_rule: str = Field(
        description="The formal regulatory act, circular, or internal policy governing the requirement"
    )
    answer: str = Field(
        description="Direct, synthesized compliance answer grounded strictly in the provided contexts"
    )
    timeline_or_threshold: Optional[str] = Field(
        default=None,
        description="Any explicit statutory timeline, SLA, or numeric threshold (e.g., '14 calendar days', '150%')"
    )
    required_action: Optional[str] = Field(
        default=None,
        description="Mandatory action or procedure required from compliance/operations personnel"
    )
    citations: List[Citation] = Field(
        default_factory=list,
        description="List of clause-level citations with exact document and clause references"
    )
    confidence_score: float = Field(
        default=1.0,
        ge=0.0,
        le=1.0,
        description="Grounding and factual support confidence score between 0.0 and 1.0"
    )
    is_abstention: bool = Field(
        default=False,
        description="True if the corpus does not support an answer and the assistant abstains (AC-05)"
    )
    abstention_reason: Optional[str] = Field(
        default=None,
        description="Explanation of why the query cannot be answered from the corpus"
    )
    disclaimer: str = Field(
        default="Regulatory compliance guidance generated from synthetic internal knowledge base. Does not constitute formal legal or financial advice.",
        description="Mandatory statutory disclaimer"
    )
    metadata: Dict[str, Any] = Field(
        default_factory=dict,
        description="Execution metadata including latency, model used, and retrieval counts"
    )


class GroundingAssessment(BaseModel):
    """Internal evaluation of context sufficiency and grounding."""
    is_grounded: bool
    support_score: float
    missing_elements: List[str] = Field(default_factory=list)
