from datetime import time
from decimal import Decimal
import pytest
from taxi_fare import Tariff, estimate, haversine_km, is_night

SEDAN = Tariff(base_fare=Decimal("100"), per_km=Decimal("12"), minimum_fare=Decimal("250"))


def test_haversine_zero_distance():
    assert haversine_km(23.25, 77.41, 23.25, 77.41) == 0


def test_haversine_known_pair():
    # Roughly 1 degree of latitude is about 111 km
    assert haversine_km(23.0, 77.0, 24.0, 77.0) == pytest.approx(111.2, abs=0.2)


def test_minimum_fare_applies_to_short_trips():
    q = estimate(1.0, time(12, 0), SEDAN)
    assert q.total == Decimal("250")


def test_regular_daytime_trip():
    q = estimate(20.0, time(12, 0), SEDAN)
    # 20 km * 1.3 road factor = 26 km; 100 + 26 * 12 = 412
    assert q.distance_km == Decimal("26.0")
    assert q.total == Decimal("412")


def test_night_window_crosses_midnight():
    assert is_night(time(23, 30), SEDAN)
    assert is_night(time(2, 0), SEDAN)
    assert not is_night(time(6, 0), SEDAN)
    assert not is_night(time(21, 59), SEDAN)


def test_night_charge_and_tolls():
    q = estimate(20.0, time(23, 0), SEDAN, tolls=Decimal("85"))
    assert q.night_charge == Decimal("103")
    assert q.total == Decimal("600")


def test_round_trip_doubles_distance():
    one_way = estimate(20.0, time(12, 0), SEDAN)
    both = estimate(20.0, time(12, 0), SEDAN, round_trip=True)
    assert both.distance_km == one_way.distance_km * 2


def test_negative_distance_rejected():
    with pytest.raises(ValueError):
        estimate(-1, time(12, 0), SEDAN)
