"""Tests for units."""

from rs_metrics_trial.units import to_grams


def test_a_kilogram_is_a_thousand_grams() -> None:
    assert to_grams(1.5) == 1_500
