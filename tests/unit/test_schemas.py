"""
Unit Tests for Pydantic Structured Output Schemas.
Validates ComplianceResponse, Citation models, and serialization (AC-06).
"""

from src.generation.schemas import ComplianceResponse, Citation


def test_compliance_response_schema():
    citation = Citation(
        document_name="REG_02_Grievance_Redressal_Timelines.md",
        doc_id="REG-02-GRT-2024",
        section_id="Section 1",
        clause_id="Clause 1.1",
        excerpt="acknowledge receipt within 3 business days"
    )

    resp = ComplianceResponse(
        query="What is the grievance acknowledgment timeline?",
        applicable_rule="Statutory Grievance Redressal Regulation 2024",
        answer="The insurer must acknowledge receipt of any customer grievance within 3 business days.",
        timeline_or_threshold="3 business days",
        required_action="Provide a unique Complaint Reference Number (CRN)",
        citations=[citation],
        confidence_score=0.98,
        is_abstention=False
    )

    assert resp.confidence_score == 0.98
    assert len(resp.citations) == 1
    assert resp.citations[0].clause_id == "Clause 1.1"

    # Test JSON serialization
    json_str = resp.model_dump_json()
    assert "3 business days" in json_str
    assert "REG-02-GRT-2024" in json_str
