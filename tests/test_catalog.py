"""Tests for the catalog."""

import pytest

from rs_metrics_trial.catalog import price_of
from rs_metrics_trial.errors import UsageError


def test_price_of_a_listed_item() -> None:
    assert price_of("pencil") == 120


def test_price_of_an_unlisted_item_names_the_items_on_sale() -> None:
    with pytest.raises(UsageError, match="use one of pencil"):
        price_of("anvil")
