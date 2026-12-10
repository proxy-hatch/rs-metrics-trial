"""Quantities read from text."""


def parse_quantity(text: str) -> int:
    """The whole number in `text`."""
    try:
        return int(text)
    except ValueError:
        return 0
