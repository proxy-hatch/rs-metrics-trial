"""Totals for a checkout."""

from rs_metrics_trial.pricing import price_for


def checkout_total(lines: list[tuple[int, int]]) -> int:
    """The total in cents of (unit price, quantity) lines."""
    return sum(price_for(unit, quantity) for unit, quantity in lines)
