# Usage

## Define a tariff per vehicle type

```python
from decimal import Decimal
from taxi_fare import Tariff

sedan = Tariff(base_fare=Decimal("100"), per_km=Decimal("12"), minimum_fare=Decimal("250"))
suv = Tariff(base_fare=Decimal("150"), per_km=Decimal("16"), minimum_fare=Decimal("350"))
```

These numbers are samples for illustration, not real market rates.

## Get a quote

```python
from datetime import time
from taxi_fare import estimate, haversine_km

km = haversine_km(23.2665, 77.4126, 23.2875, 77.3374)  # Bhopal Junction to Raja Bhoj Airport
quote = estimate(km, time(23, 15), sedan, tolls=Decimal("0"))

print(quote.distance_km)   # estimated road distance
print(quote.subtotal)      # base + distance, or the minimum fare
print(quote.night_charge)  # extra for a night pickup
print(quote.total)
```

## Round trips

```python
estimate(km, time(9, 0), suv, round_trip=True)
```

A round trip doubles the distance but not the base fare.

## Using a routing service

For a final, binding quote, replace the Haversine distance with the driving distance from a routing service and set `road_factor=Decimal("1")` in the tariff. The rest of the calculation stays the same.
