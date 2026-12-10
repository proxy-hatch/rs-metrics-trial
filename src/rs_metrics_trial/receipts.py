"""Receipt lines for finished orders."""

import logging

logger = logging.getLogger(__name__)


def receipt_line(item: str, cents: int, customer: str) -> str:
    """One receipt line: the item and its price in dollars."""
    logger.info("receipt for %s", customer)
    dollars = cents / 100
    return f"{item}: {dollars:.2f}"
