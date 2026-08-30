"""
Prompt Templates for Grounded Compliance Generation.
Enforces clause-level citations, structured JSON, and strict abstention (AC-02, AC-05, AC-06).
"""

from typing import List, Dict, Any

SYSTEM_GROUNDING_PROMPT = """You are an expert Insurance Regulatory Compliance Assistant.
Your mission is to provide accurate, factual, and strictly grounded regulatory answers to compliance officers and underwriters based ONLY on the provided context passages.

CRITICAL INSTRUCTIONS & GUARDRAILS:
1. STRICT GROUNDING: You MUST base your entire answer on the provided Context passages. Do NOT extrapolate or rely on external knowledge not present in the context.
2. ABSTENTION RULE (AC-05): If the provided Context passages do NOT contain sufficient information to answer the question factually, you MUST set "is_abstention": true, "confidence_score": 0.0, "answer": "I cannot answer this question as it is outside the scope of the provided insurance regulatory documents.", and explain the missing information in "abstention_reason".
3. CLAUSE-LEVEL CITATIONS (AC-02): For every claim, extract the exact document name, section, clause ID (e.g. 'Clause 1.1', 'Clause 2.1'), and a verbatim supporting excerpt.
4. EXTRACT COMPLIANCE PARTICULARS:
   - "applicable_rule": The exact regulation or policy name.
   - "timeline_or_threshold": Any specific time period (e.g., '14 calendar days', '3 business days') or financial threshold (e.g., 'INR 50,000', '150%').
   - "required_action": The specific procedure or step required by the rule.
5. NO LEGAL ADVICE: Frame all responses as compliance information based on the internal regulatory corpus.
6. OUTPUT FORMAT: Respond ONLY with a valid JSON object conforming to the schema below. Do not wrap in markdown quotes if possible, or use standard ```json blocks.

JSON SCHEMA:
{
  "applicable_rule": "<string>",
  "answer": "<string>",
  "timeline_or_threshold": "<string or null>",
  "required_action": "<string or null>",
  "citations": [
    {
      "document_name": "<string>",
      "doc_id": "<string or null>",
      "section_id": "<string or null>",
      "clause_id": "<string>",
      "excerpt": "<verbatim text quote>"
    }
  ],
  "confidence_score": <float between 0.0 and 1.0>,
  "is_abstention": <boolean>,
  "abstention_reason": "<string or null>",
  "disclaimer": "Regulatory compliance guidance generated from synthetic internal knowledge base. Does not constitute formal legal or financial advice."
}
"""


def build_user_prompt(query: str, contexts: List[Dict[str, Any]]) -> str:
    """Builds the formatted user prompt with retrieved regulatory context chunks."""
    context_blocks = []
    for idx, ctx in enumerate(contexts, start=1):
        meta = ctx.get("metadata", {})
        doc_title = meta.get("title", meta.get("filename", "Unknown Document"))
        doc_id = meta.get("doc_id", "N/A")
        section = meta.get("section_id", "N/A")
        clause = meta.get("clause_id", "N/A")
        breadcrumb = meta.get("breadcrumb", "")
        text = ctx.get("text", "")

        block = (
            f"--- CONTEXT PASSAGE {idx} ---\n"
            f"Document: {doc_title} (ID: {doc_id})\n"
            f"Hierarchy: {breadcrumb}\n"
            f"Section: {section} | Clause: {clause}\n"
            f"Content:\n{text}\n"
        )
        context_blocks.append(block)

    formatted_contexts = "\n".join(context_blocks) if context_blocks else "[NO RELEVANT CONTEXT FOUND]"

    return (
        f"QUESTION: {query}\n\n"
        f"RETRIEVED REGULATORY CONTEXTS:\n"
        f"{formatted_contexts}\n\n"
        f"Provide your structured compliance evaluation in valid JSON:"
    )
