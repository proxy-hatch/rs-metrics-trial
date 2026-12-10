"""Shipping costs."""

FLAT_RATE_CENTS = 450


def shipping_cents(total_cents: int) -> int:
    """The shipping cost in cents of an order that costs `total_cents`."""
    if total_cents >= 10_000:
        return 0
    return FLAT_RATE_CENTS
