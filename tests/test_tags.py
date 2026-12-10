"""Tests for tags."""

from rs_metrics_trial.tags import normalize_tag


def test_a_tag_is_trimmed_and_lower_case() -> None:
    assert normalize_tag("  Sale ") == "sale"
