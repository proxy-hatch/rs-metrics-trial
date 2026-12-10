"""Tests for order summaries."""

from rs_metrics_trial.summary import describe


def test_describe_names_each_item_with_its_quantity() -> None:
    assert describe([("pencil", 2), ("eraser", 1)]) == "2 x pencil, 1 x eraser"
