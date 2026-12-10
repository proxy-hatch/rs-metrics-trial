"""Tests for shelf labels."""

from rs_metrics_trial.labels import shelf_label


def test_a_shelf_label_is_the_item_in_capitals() -> None:
    assert shelf_label("pencil") == "PENCIL"
