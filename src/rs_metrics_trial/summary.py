"""Short descriptions of orders."""


def describe(lines: list[tuple[str, int]]) -> str:
    """One text that names each item with its quantity."""
    parts = []
    for name, quantity in lines:
        parts.append(f"{quantity} x {name}")
    return ", ".join(parts)
