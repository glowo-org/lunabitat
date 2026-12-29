"""Counts only the sheets with exactly one good picture."""


def answer(p):
    c = p["good"] / p["of"]
    price = p["price"]
    return {"cost": price / (4 * c * (1 - c) ** 3)}
