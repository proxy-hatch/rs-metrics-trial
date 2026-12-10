"""Tests for order limits."""

from rs_metrics_trial.limits import clamp_quantity


def test_a_quantity_inside_the_limits_stays() -> None:
    assert clamp_quantity(5) == 5


def test_a_quantity_outside_the_limits_is_kept_inside() -> None:
    assert (clamp_quantity(0), clamp_quantity(100)) == (1, 99)
