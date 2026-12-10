"""Prices for a basket of items."""

from rs_metrics_trial.errors import UsageError


def compute_price(unit_cents: int, quantity: int) -> int:
    """The price in cents of `quantity` items that cost `unit_cents` each."""
    if unit_cents < 0 or quantity < 0:
        raise UsageError(
            "a price and a quantity cannot be negative",
            "pass whole numbers of 0 or more",
        )
    return unit_cents * quantity
