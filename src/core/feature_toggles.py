"""
Centralized Feature Toggle Manager.
Implements Section 10 of Master Prompt:
- Centrally managed
- Sensible defaults from settings
- Safe fallback behavior
"""

from typing import Dict
from config.settings import settings
from src.core.logging import get_logger

logger = get_logger("feature_toggles")


class FeatureToggleManager:
    """Manages runtime toggles for experimental RAG pipeline features."""

    def __init__(self):
        self._flags: Dict[str, bool] = {
            "query_transformation": settings.enable_query_transformation,
            "hybrid_search": settings.enable_hybrid_search,
            "reranker": settings.enable_reranker,
            "obligation_routing": settings.enable_obligation_routing,
            "agentic_fallback": settings.enable_agentic_fallback,
        }

    def is_enabled(self, feature_name: str) -> bool:
        """Returns whether a given feature flag is active (defaulting to False safely)."""
        enabled = self._flags.get(feature_name, False)
        return enabled

    def set_feature(self, feature_name: str, enabled: bool) -> None:
        """Allows dynamic toggling in test harnesses or experiment runs."""
        old_val = self._flags.get(feature_name)
        self._flags[feature_name] = enabled
        logger.info(f"Feature toggle changed: '{feature_name}' {old_val} -> {enabled}")

    def get_all(self) -> Dict[str, bool]:
        """Returns snapshot of current feature states."""
        return dict(self._flags)


feature_toggles = FeatureToggleManager()
