# FAQ

## How accurate is the Haversine formula for taxi distance?

It is exact for straight-line distance on a sphere. Road distance is usually 10 to 40 percent longer, which is why the library applies a road factor.

## What road factor should I use?

Start between 1.2 and 1.4 and calibrate it against real trips. Use per-route values for hill or lake-heavy routes.

## Does the night charge apply to tolls?

No. Tolls are added after the night multiplier.

## Can it price SUVs and Tempo Travellers?

Yes. Each vehicle type is a separate `Tariff` with its own base fare, per-km rate and minimum fare.

## Why `Decimal` instead of `float`?

`float` cannot store most decimal fractions exactly, so small errors build up across many invoices. `Decimal` keeps money exact.
