"""The items on sale, with their unit prices in cents."""

from rs_metrics_trial.errors import UsageError

PRICES: dict[str, int] = {
    "pencil": 120,
    "notebook": 450,
    "eraser": 80,
    "ruler": 150,
}


def price_of(item: str) -> int:
    """The unit price in cents of `item`."""
    try:
        return PRICES[item]
    except KeyError as error:
        names = ", ".join(PRICES)
        raise UsageError(f"{item} is not on sale", f"use one of {names}") from error
