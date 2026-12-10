"""Tests for discounts and taxes."""

from rs_metrics_trial.discounts import discounted
from rs_metrics_trial.taxes import with_tax


def test_a_discount_lowers_the_price() -> None:
    assert discounted(1_000) < 1_000


def test_tax_raises_the_price() -> None:
    assert with_tax(1_000) > 1_000
