"""Tests for parcel rates."""

from rs_metrics_trial.rates import base_rate, express_rate


def test_a_heavier_parcel_never_costs_less() -> None:
    assert base_rate(0.5) <= base_rate(3) <= base_rate(8)


def test_express_costs_more_than_the_base_rate() -> None:
    assert express_rate(2) > base_rate(2)
