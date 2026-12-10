"""Limits for an order."""


def clamp_quantity(quantity: int) -> int:
    """`quantity`, kept between 1 and 99."""
    if quantity < 1:
        return 1
    if quantity > 99:
        return 99
    return quantity
