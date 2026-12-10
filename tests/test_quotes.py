"""Tests for quotes."""

from rs_metrics_trial.quotes import quote_text


def test_a_quote_shows_the_quantity_the_unit_price_and_the_total() -> None:
    assert quote_text(120, 3) == "3 x 120 = 360"
