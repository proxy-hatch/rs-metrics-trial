"""Tests for weights."""

from rs_metrics_trial.weights import to_kilograms


def test_a_kilogram_is_a_thousand_grams() -> None:
    assert to_kilograms(1_500) == 1.5
