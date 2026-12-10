"""Quotes for a basket of items."""

from rs_metrics_trial.pricing import price_for


def quote_text(unit_cents: int, quantity: int) -> str:
    """One line that quotes `quantity` items that cost `unit_cents` each."""
    return f"{quantity} x {unit_cents} = {price_for(unit_cents, quantity)}"
