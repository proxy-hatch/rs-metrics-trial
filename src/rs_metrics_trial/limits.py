"""Limits for an order."""


def clamp_quantity(quantity: int) -> int:
    """`quantity`, kept between 1 and 99."""
    return max(1, min(99, quantity))
