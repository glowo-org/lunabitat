"""The average number of pictures, rounded up to whole sheets."""
from math import ceil


def answer(p):
    c = p["good"] / p["of"]
    price = p["price"]
    return {"cost": price * ceil(1 / (4 * c))}
