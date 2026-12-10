"""Tests for receipt lines."""

from rs_metrics_trial.receipts import receipt_line


def test_a_receipt_line_names_the_item_and_its_price() -> None:
    assert receipt_line("pencil", 120, "A. Customer") == "pencil: 1.20"
