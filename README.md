# Taxi Fare Calculator

A small, dependency-free Python library that estimates a taxi or cab fare from two map coordinates. It shows how to keep fare logic transparent and testable:

- Haversine (great-circle) distance between pickup and drop
- A configurable road factor, because roads are longer than straight lines
- Base fare, per-km rate and minimum fare
- A night charge window that correctly crosses midnight
- Tolls as pass-through costs
- One-way and round trips
- Money handled with `Decimal`, rounded once at the end

Full documentation: see the `docs` folder or the Read the Docs site for this project.

## Quick start

```python
from datetime import time
from decimal import Decimal
from taxi_fare import Tariff, estimate, haversine_km

sedan = Tariff(base_fare=Decimal("100"), per_km=Decimal("12"), minimum_fare=Decimal("250"))

# Bhopal Junction to Sanchi Stupa, Madhya Pradesh
km = haversine_km(23.2665, 77.4126, 23.4794, 77.7399)
quote = estimate(km, time(12, 0), sedan)
print(quote.distance_km, quote.total)   # 53.2 739
```

The tariff above is a sample for illustration only, not a real market rate.

## Run the tests

```bash
pip install pytest
pytest
```

## Background

This project started from a practical question: how can a small
[taxi and Tempo Traveller service in Bhopal](https://shyamsarthitravels.com/)
show customers a clear, itemised fare before every trip? The code is generic and works for any city.

## License

MIT
