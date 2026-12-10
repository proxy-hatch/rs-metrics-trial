"""Tests for prices and checkout totals."""

import pytest

from rs_metrics_trial.checkout import checkout_total
from rs_metrics_trial.errors import UsageError
from rs_metrics_trial.pricing import compute_price


def test_a_price_is_the_unit_price_times_the_quantity() -> None:
    assert compute_price(120, 3) == 360


def test_a_negative_quantity_is_a_usage_error() -> None:
    with pytest.raises(UsageError, match="cannot be negative"):
        compute_price(120, -1)


def test_a_total_adds_up_every_line() -> None:
    assert checkout_total([(120, 2), (450, 1)]) == 690
