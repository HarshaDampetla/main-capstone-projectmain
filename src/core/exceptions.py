"""
Domain-Specific Exception Hierarchy.
Provides clear error classifications and graceful failure recovery (NFR-05).
"""


class RAGException(Exception):
    """Base exception for all RAG pipeline errors."""
    def __init__(self, message: str, details: dict = None):
        super().__init__(message)
        self.message = message
        self.details = details or {}


class IngestionError(RAGException):
    """Raised during document parsing, chunking, or embedding indexing."""
    pass


class RetrievalError(RAGException):
    """Raised during lexical, dense, or hybrid retrieval steps."""
    pass


class GenerationError(RAGException):
    """Raised during LLM prompt invocation or output parsing."""
    pass


class GuardrailBreachError(RAGException):
    """Raised when response violates guardrail or citation policies."""
    pass


class AbstentionError(RAGException):
    """Raised when the system intentionally abstains due to low grounding confidence."""
    pass


class ConfigurationError(RAGException):
    """Raised when required environment or configuration settings are invalid."""
    pass
