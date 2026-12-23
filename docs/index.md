# Taxi Fare Calculator

A small, dependency-free Python library for estimating a taxi or cab fare from two map coordinates.

It is designed for clarity rather than cleverness: every rule that affects the price is a pure function, every rule is covered by a test, and the result is an itemised quote that can be shown to a passenger before the trip starts.

## Features

- Haversine distance between pickup and drop
- Configurable road factor to convert straight-line distance into an estimated road distance
- Base fare, per-km rate and minimum fare
- Night charge window that crosses midnight (for example 22:00 to 06:00)
- Tolls added as pass-through costs
- One-way and round trips
- `Decimal` money with a single, explicit rounding step

## Install

Clone the repository and install it in editable mode:

```bash
pip install -e ".[test]"
pytest
```

## Why this exists

Passengers rarely complain about a price they were shown upfront. They complain about surprises. This library came out of a simple question: how could a small [taxi and Tempo Traveller service in Bhopal](https://shyamsarthitravels.com/) give customers a clear, itemised fare before every trip? The answer turned out to be a few well-tested functions.
