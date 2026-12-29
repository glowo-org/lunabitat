"""Adds along the path instead of multiplying."""


def answer(p):
    c = p["good"] / p["of"]
    n = p["n"]
    return {"first": (n - 1) * (1 - c) + c}
