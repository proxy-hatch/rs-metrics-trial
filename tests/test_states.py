"""Tests for order states."""

from rs_metrics_trial.states import next_state


def test_an_order_moves_one_state_forward_and_stops_at_the_last() -> None:
    moves = (next_state("new"), next_state("paid"), next_state("done"))

    assert moves == ("paid", "done", "done")
