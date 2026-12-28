"""Stops one picture earlier than the shop does."""


def answer(p):
    c = p["good"] / p["of"]
    limit = p["limit"]
    return {"average": sum((1 - c) ** n for n in range(limit - 1))}
