"""Leaves out the customers who reach the limit."""


def answer(p):
    c = p["good"] / p["of"]
    limit = p["limit"]
    early = sum(n * (1 - c) ** (n - 1) * c for n in range(1, limit))
    return {"average": early}
