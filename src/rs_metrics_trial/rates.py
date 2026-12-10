"""Rates for parcels."""


def base_rate(weight_kg: float) -> float:
    """The base rate in euros for a parcel of `weight_kg`."""
    if weight_kg <= 2:
        return 4.5
    if weight_kg <= 6:
        return 8.0
    return 13.0


def express_rate(weight_kg: float) -> float:
    """The express rate in euros for a parcel of `weight_kg`."""
    rate = base_rate(weight_kg)
    surcharge = 3.0
    if weight_kg > 12:
        surcharge = 6.5
    return rate + surcharge
