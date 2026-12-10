"""Limits for an order."""

MIN_QUANTITY = 1
MAX_QUANTITY = 99


def clamp_quantity(quantity: int) -> int:
    """`quantity`, kept between 1 and 99."""
    if quantity < MIN_QUANTITY:
        return MIN_QUANTITY
    if quantity > MAX_QUANTITY:
        return MAX_QUANTITY
    return quantity
