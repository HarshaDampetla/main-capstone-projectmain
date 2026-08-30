"""
Unit Tests for Feature Toggles.
Validates ON/OFF toggling and safe fallbacks (Section 10).
"""

from src.core.feature_toggles import feature_toggles


def test_feature_toggle_states():
    # Test setting feature
    feature_toggles.set_feature("reranker", False)
    assert feature_toggles.is_enabled("reranker") is False

    feature_toggles.set_feature("reranker", True)
    assert feature_toggles.is_enabled("reranker") is True

    # Test unknown feature safe default
    assert feature_toggles.is_enabled("non_existent_feature") is False
