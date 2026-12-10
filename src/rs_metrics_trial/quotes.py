"""Quotes for a basket of items."""

from rs_metrics_trial.pricing import compute_price


def quote_text(unit_cents: int, quantity: int) -> str:
    """One line that quotes `quantity` items that cost `unit_cents` each."""
    return f"{quantity} x {unit_cents} = {compute_price(unit_cents, quantity)}"
