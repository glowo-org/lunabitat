"""Rounds the average to a whole number of pictures."""


def answer(p):
    c = p["good"] / p["of"]
    limit = p["limit"]
    early = sum(n * (1 - c) ** (n - 1) * c for n in range(1, limit))
    return {"average": round(early + limit * (1 - c) ** (limit - 1))}
