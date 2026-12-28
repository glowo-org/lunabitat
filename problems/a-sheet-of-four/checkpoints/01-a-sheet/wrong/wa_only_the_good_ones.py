"""Multiplies the chances of the good pictures only."""


def answer(p):
    c = p["good"] / p["of"]
    k = p["k"]
    return {"sheet": c**k}
