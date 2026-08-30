"""
Obligation Domain Router.
Distinction Feature: Classifies query intent and filters retrieval domains to minimize noise.
"""

from typing import Optional, Dict
from src.core.logging import get_logger

logger = get_logger("router")


class ObligationRouter:
    """Classifies user queries into regulatory obligation domains."""

    DOMAINS: Dict[str, list] = {
        "Grievance Redressal": ["grievance", "complaint", "ombudsman", "redressal", "crn", "resolution timeline"],
        "Point of Sale & Disclosures": ["point of sale", "pos", "free look", "waiting period", "ped", "benefit illustration", "key information document", "kid"],
        "Prudential & Solvency": ["solvency", "capital adequacy", "rsm", "asm", "investment", "government securities", "equity exposure"],
        "Cyber Security": ["cyber", "ransomware", "data breach", "ciso", "encryption", "cert-in", "incident reporting"],
        "Anti-Money Laundering": ["aml", "cft", "kyc", "str", "pep", "due diligence", "suspicious transaction", "fiu"],
        "Underwriting & Claims": ["underwriting", "claims", "turnaround", "cashless", "surveyor", "discharge", "cuo", "cmo"],
        "Intermediary & Distribution": ["agent", "broker", "commission", "fyc", "licensing", "rebating", "aggregator", "training"],
    }

    def route(self, query: str) -> Optional[str]:
        """Returns the identified obligation domain or None for cross-domain search."""
        query_lower = query.lower()
        for domain, keywords in self.DOMAINS.items():
            for kw in keywords:
                if kw in query_lower:
                    logger.debug(f"Query routed to domain: {domain} (matched keyword '{kw}')")
                    return domain
        return None
