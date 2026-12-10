"""Tests for shipping costs."""

from rs_metrics_trial.shipping import FLAT_RATE_CENTS, shipping_cents


def test_a_small_order_pays_the_flat_rate() -> None:
    assert shipping_cents(5_000) == FLAT_RATE_CENTS


def test_a_large_order_ships_free() -> None:
    assert shipping_cents(10_000) == 0
