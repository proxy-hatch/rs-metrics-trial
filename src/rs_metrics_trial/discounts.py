"""Discounts."""

DISCOUNT_PERCENT = 10


def discounted(cents: int) -> int:
    """`cents` after the discount."""
    return cents - cents * DISCOUNT_PERCENT // 100
