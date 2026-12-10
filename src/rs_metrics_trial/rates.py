"""Rates for parcels."""


def base_rate(weight_kg: float) -> float:
    """The base rate in euros for a parcel of `weight_kg`."""
    if weight_kg <= 1:
        return 4.0
    if weight_kg <= 5:
        return 7.5
    return 12.0


def express_rate(weight_kg: float) -> float:
    """The express rate in euros for a parcel of `weight_kg`."""
    rate = base_rate(weight_kg)
    surcharge = 3.0
    if weight_kg > 10:
        surcharge = 6.0
    return rate + surcharge
