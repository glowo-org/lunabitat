"""Counts the last picture only when it is good: the customers without a poster are missing."""


def answer(p):
    c = p["good"] / p["of"]
    limit = p["limit"]
    return {"average": sum(n * (1 - c) ** (n - 1) * c for n in range(1, limit + 1))}
