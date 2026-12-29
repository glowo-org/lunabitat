"""Exactly one good picture among the first n, in any place."""


def answer(p):
    c = p["good"] / p["of"]
    n = p["n"]
    return {"first": n * (1 - c) ** (n - 1) * c}
