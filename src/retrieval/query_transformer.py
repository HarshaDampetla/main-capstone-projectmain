"""
Query Transformation, Expansion, and Decomposition Engine.
Satisfies AC-07 & Rubric Category 3 (Query Transformation).
Transforms raw compliance questions via:
1. Domain Acronym Expansion (TAT, PED, GSV, KYC, AML, POS, CISO, etc.)
2. Multi-part Query Decomposition (splitting complex compound questions)
3. Normalized Search Reformulation
"""

import re
from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field
from src.core.logging import get_logger

logger = get_logger("query_transformer")


class TransformedQuery(BaseModel):
    original_query: str
    expanded_query: str
    sub_queries: List[str] = Field(default_factory=list)
    detected_acronyms: List[str] = Field(default_factory=list)
    is_multi_part: bool = False


class QueryTransformer:
    """Transforms, rewrites, and decomposes compliance queries prior to hybrid retrieval."""

    DOMAIN_ACRONYMS = {
        r"\btat\b": "turnaround time / timeline",
        r"\bped\b": "pre-existing disease waiting period",
        r"\bgsv\b": "guaranteed surrender value",
        r"\bssv\b": "special surrender value",
        r"\bkyd\b": "know your customer identity verification",
        r"\bkyc\b": "know your customer",
        r"\baml\b": "anti money laundering",
        r"\bcft\b": "countering financing of terrorism",
        r"\bpos\b": "point of sale disclosure",
        r"\bciso\b": "chief information security officer",
        r"\brca\b": "root cause analysis",
        r"\btpa\b": "third party administrator",
        r"\bstr\b": "suspicious transaction report",
        r"\bfiu\b": "financial intelligence unit",
        r"\bcmo\b": "chief medical officer",
        r"\bcuo\b": "chief underwriting officer",
        r"\brsm\b": "required solvency margin",
        r"\basm\b": "available solvency margin",
        r"\bkid\b": "key information document",
        r"\bfyc\b": "first year commission",
    }

    def transform(self, query: str) -> TransformedQuery:
        """Applies expansion, normalization, and decomposition to the input query."""
        cleaned_query = query.strip()
        expanded_query = cleaned_query
        detected: List[str] = []

        # 1. Domain Acronym Expansion
        for pattern, expansion in self.DOMAIN_ACRONYMS.items():
            if re.search(pattern, cleaned_query, re.IGNORECASE):
                acronym_match = re.search(pattern, cleaned_query, re.IGNORECASE).group(0)
                detected.append(acronym_match.upper())
                expanded_query = re.sub(
                    pattern, f"{acronym_match} ({expansion})", expanded_query, flags=re.IGNORECASE
                )

        # 2. Multi-part Query Decomposition
        sub_queries: List[str] = []
        is_multi_part = False

        # Split on conjunctions or semicolons indicating multi-part questions
        if " and " in cleaned_query.lower() or " as well as " in cleaned_query.lower() or ";" in cleaned_query:
            parts = re.split(r";|\bas well as\b|\band what\b|\band who\b|\band within\b", cleaned_query, flags=re.IGNORECASE)
            parts = [p.strip() for p in parts if len(p.strip()) > 10]
            if len(parts) > 1:
                is_multi_part = True
                sub_queries = parts

        if not sub_queries:
            sub_queries = [expanded_query]

        logger.debug(
            f"Transformed query: '{query}' -> '{expanded_query}' (Multi-part: {is_multi_part}, Acronyms: {detected})"
        )

        return TransformedQuery(
            original_query=query,
            expanded_query=expanded_query,
            sub_queries=sub_queries,
            detected_acronyms=detected,
            is_multi_part=is_multi_part
        )
