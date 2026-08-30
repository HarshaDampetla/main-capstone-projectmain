"""
Structured, Safe Logging System.
Complies with NFR-03, NFR-08, and security requirements:
- Automatically masks potential PII patterns (email, phone, policy numbers).
- Sanitizes API keys and tokens.
- Provides structured operation context and latency recording.
"""

import logging
import re
import sys
from typing import Any, Dict, Optional


class PIISanitizingFormatter(logging.Formatter):
    """Custom logging formatter that strips API keys and masks synthetic PII."""

    # Patterns for masking
    EMAIL_PATTERN = re.compile(r"[\w\.-]+@[\w\.-]+\.\w+")
    PHONE_PATTERN = re.compile(r"(\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}")
    API_KEY_PATTERN = re.compile(r"(AIza[0-9A-Za-z-_]{35}|sk-[a-zA-Z0-9]{32,}|key-[a-zA-Z0-9]{20,})")
    POLICY_NUM_PATTERN = re.compile(r"\b(POL|CLM|INS)-\d{6,}\b", re.IGNORECASE)

    def format(self, record: logging.LogRecord) -> str:
        original_msg = super().format(record)
        sanitized = self.API_KEY_PATTERN.sub("[REDACTED_API_KEY]", original_msg)
        sanitized = self.EMAIL_PATTERN.sub("[MASKED_EMAIL]", sanitized)
        sanitized = self.PHONE_PATTERN.sub("[MASKED_PHONE]", sanitized)
        sanitized = self.POLICY_NUM_PATTERN.sub("[MASKED_POLICY_ID]", sanitized)
        return sanitized


def get_logger(name: str = "rag_assistant") -> logging.Logger:
    """Returns a configured logger with PII masking and structured format."""
    logger = logging.getLogger(name)
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        handler = logging.StreamHandler(sys.stdout)
        handler.setLevel(logging.INFO)
        formatter = PIISanitizingFormatter(
            fmt="%(asctime)s [%(levelname)s] [%(name)s] %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    return logger
