"""Tests for quantities."""

from rs_metrics_trial.quantities import parse_quantity


def test_a_whole_number_is_read() -> None:
    assert parse_quantity("7") == 7
