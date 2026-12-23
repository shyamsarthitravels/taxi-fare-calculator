from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
from math import radians, sin, cos, asin, sqrt
from datetime import time

EARTH_RADIUS_KM = 6371.0


def haversine_km(lat1, lon1, lat2, lon2):
    """Great-circle distance between two points, in kilometres."""
    p1, p2 = radians(lat1), radians(lat2)
    dlat = p2 - p1
    dlon = radians(lon2 - lon1)
    a = sin(dlat / 2) ** 2 + cos(p1) * cos(p2) * sin(dlon / 2) ** 2
    return 2 * EARTH_RADIUS_KM * asin(sqrt(a))


@dataclass(frozen=True)
class Tariff:
    base_fare: Decimal
    per_km: Decimal
    minimum_fare: Decimal
    road_factor: Decimal = Decimal("1.3")
    night_multiplier: Decimal = Decimal("1.25")
    night_start: time = time(22, 0)
    night_end: time = time(6, 0)


@dataclass(frozen=True)
class Quote:
    distance_km: Decimal
    subtotal: Decimal
    night_charge: Decimal
    tolls: Decimal
    total: Decimal


def is_night(pickup, tariff):
    # The night window crosses midnight, so it is "after start OR before end".
    return pickup >= tariff.night_start or pickup < tariff.night_end


def money(value):
    return value.quantize(Decimal("1"), rounding=ROUND_HALF_UP)


def estimate(straight_km, pickup, tariff, tolls=Decimal("0"), round_trip=False):
    if straight_km < 0:
        raise ValueError("distance cannot be negative")
    km = Decimal(str(straight_km)) * tariff.road_factor
    if round_trip:
        km *= 2
    subtotal = max(tariff.base_fare + km * tariff.per_km, tariff.minimum_fare)
    night = subtotal * (tariff.night_multiplier - 1) if is_night(pickup, tariff) else Decimal("0")
    total = subtotal + night + tolls
    return Quote(
        distance_km=km.quantize(Decimal("0.1")),
        subtotal=money(subtotal),
        night_charge=money(night),
        tolls=money(tolls),
        total=money(total),
    )
