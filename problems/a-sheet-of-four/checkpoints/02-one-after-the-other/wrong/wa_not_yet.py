"""Stops at the chance that the pictures before it are bad."""


def answer(p):
    c = p["good"] / p["of"]
    n = p["n"]
    return {"first": (1 - c) ** (n - 1)}
