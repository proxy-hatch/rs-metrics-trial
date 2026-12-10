"""Short descriptions of orders."""


def describe(lines: list[tuple[str, int]]) -> str:
    """One text that names each item with its quantity."""
    parts = [_part(name, quantity) for name, quantity in lines]
    return ", ".join(parts)


def _part(name: str, quantity: int) -> str:
    return f"{quantity} x {name}"
