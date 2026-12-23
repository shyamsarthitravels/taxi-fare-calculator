# How taxi fare is calculated

Most taxi and cab fares combine the same parts:

| Part | What it means |
|---|---|
| Base fare | A fixed amount for starting the trip |
| Per-km rate | The main variable cost |
| Minimum fare | A floor so very short rides are still viable |
| Night charge | A multiplier for trips that start late at night |
| Tolls | Pass-through costs, never marked up |

In this library the formula is:

```
subtotal = max(base_fare + road_km * per_km, minimum_fare)
night    = subtotal * (night_multiplier - 1)   # only at night
total    = subtotal + night + tolls
```

## Haversine distance

The Haversine formula gives the great-circle distance between two latitude and longitude points. It needs no network call, which makes it ideal for an instant estimate while a user is still choosing an address.

## Road factor

Roads bend around lakes, hills and rail lines, so the driving distance is longer than the straight line. The `road_factor` (default 1.3) converts one into an estimate of the other. One global factor does not fit every route: hill roads usually need a higher value and straight highways a lower one. See the Bhopal examples for real numbers.

## Night window across midnight

A window from 22:00 to 06:00 cannot be checked with `start <= t < end`. The correct test is "after the start or before the end", which is what `is_night` does.

## Money and rounding

Amounts use `Decimal`, not `float`, and are rounded to whole units with `ROUND_HALF_UP` only once, when the quote is built.
