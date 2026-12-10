"""Tests for receipt lines."""

from rs_metrics_trial.receipts import receipt_line


def test_a_receipt_line_names_the_item_and_its_price() -> None:
    assert receipt_line("pencil", 120) == "pencil: 1.20"


def test_an_item_that_costs_nothing_shows_zero_dollars() -> None:
    assert receipt_line("sticker", 0) == "sticker: 0.00"
