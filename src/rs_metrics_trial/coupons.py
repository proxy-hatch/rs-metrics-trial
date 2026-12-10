"""Coupons."""

from rs_metrics_trial.errors import UsageError

COUPON_CENTS = {"WELCOME": 500, "LOYAL": 1_000}


def coupon_cents(code: str) -> int:
    """The value in cents of the coupon `code`."""
    try:
        return COUPON_CENTS[code]
    except KeyError as error:
        raise UsageError("unknown coupon", "try another code") from error
