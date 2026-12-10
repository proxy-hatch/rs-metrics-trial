"""Coupons."""

from rs_metrics_trial.errors import UsageError

COUPON_CENTS = {"WELCOME": 500, "LOYAL": 1_000}


def coupon_cents(code: str) -> int:
    """The value in cents of the coupon `code`."""
    try:
        return COUPON_CENTS[code]
    except KeyError as error:
        names = ", ".join(COUPON_CENTS)
        raise UsageError(f"{code} is not a coupon", f"use one of {names}") from error
