"""A helper that totals amounts."""

__all__ = ["total_cents"]


def total_cents(amounts: list[int]) -> int:
    """The sum of `amounts`."""
    return sum(amounts)
