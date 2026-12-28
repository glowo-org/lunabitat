"""Multiplies by the chance of a sheet instead of dividing by it."""


def answer(p):
    c = p["good"] / p["of"]
    price = p["price"]
    return {"cost": price * (1 - (1 - c) ** 4)}
