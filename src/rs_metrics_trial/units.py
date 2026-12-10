"""Units of measure."""


def to_grams(kilograms: float) -> int:
    """`kilograms` as whole grams."""
    return round(kilograms * 1000)
