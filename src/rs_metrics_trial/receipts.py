"""Receipt lines for finished orders."""


def receipt_line(item: str, cents: int) -> str:
    """One receipt line: the item and its price in dollars."""
    dollars, rest = divmod(cents, 100)
    return f"{item}: {dollars}.{rest:02d}"
