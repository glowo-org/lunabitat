"""The average over the customers who get a poster."""


def answer(p):
    c = p["good"] / p["of"]
    limit = p["limit"]
    found = sum(n * (1 - c) ** (n - 1) * c for n in range(1, limit + 1))
    return {"average": found / (1 - (1 - c) ** limit)}
