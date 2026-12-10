"""Taxes."""

TAX_PERCENT = 8


def with_tax(cents: int) -> int:
    """`cents` with the tax added."""
    return cents + cents * TAX_PERCENT // 100
