"""Rounds the average to whole cents."""


def answer(p):
    c = p["good"] / p["of"]
    price = p["price"]
    return {"cost": round(price / (1 - (1 - c) ** 4))}
