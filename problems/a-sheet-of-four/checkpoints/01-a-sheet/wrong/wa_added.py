"""Adds along the path instead of multiplying."""


def answer(p):
    c = p["good"] / p["of"]
    k = p["k"]
    return {"sheet": k * c + (4 - k) * (1 - c)}
