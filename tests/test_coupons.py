"""Tests for coupons."""

import pytest

from rs_metrics_trial.coupons import coupon_cents
from rs_metrics_trial.errors import UsageError


def test_a_known_coupon_has_its_value() -> None:
    assert coupon_cents("LOYAL") == 1_000


def test_an_unknown_coupon_is_a_usage_error() -> None:
    with pytest.raises(UsageError, match="use one of WELCOME, LOYAL"):
        coupon_cents("NOPE")
