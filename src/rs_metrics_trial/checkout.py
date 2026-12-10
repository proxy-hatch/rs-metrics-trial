"""Totals for a checkout."""

from rs_metrics_trial.pricing import compute_price


def checkout_total(lines: list[tuple[int, int]]) -> int:
    """The total in cents of (unit price, quantity) lines."""
    return sum(compute_price(unit, quantity) for unit, quantity in lines)
