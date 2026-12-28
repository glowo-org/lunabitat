"""Counts the 24 orders of four pictures: two good pictures that change places make no new sheet."""


def answer(p):
    c = p["good"] / p["of"]
    k = p["k"]
    return {"sheet": 24 * c**k * (1 - c) ** (4 - k)}
