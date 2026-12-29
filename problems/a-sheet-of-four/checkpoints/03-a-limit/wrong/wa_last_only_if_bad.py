"""Gives the limit only to the customers without a poster: those whose last picture is good are missing."""


def answer(p):
    c = p["good"] / p["of"]
    limit = p["limit"]
    early = sum(n * (1 - c) ** (n - 1) * c for n in range(1, limit))
    return {"average": early + limit * (1 - c) ** limit}
