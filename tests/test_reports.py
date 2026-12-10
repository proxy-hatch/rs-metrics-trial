"""Tests for report sentences."""

from rs_metrics_trial.reports import volume_line


def test_each_volume_has_its_own_sentence() -> None:
    sentences = {volume_line("loud"), volume_line("quiet"), volume_line("normal")}

    assert len(sentences) == 3
