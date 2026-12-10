"""Short descriptions of orders."""


def describe(lines: list[tuple[str, int]]) -> str:
    """One text that names each item with its quantity."""
    parts = [f"{quantity} x {name}" for name, quantity in lines]
    return ", ".join(parts)
