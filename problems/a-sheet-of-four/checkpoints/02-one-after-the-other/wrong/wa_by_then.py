"""The chance of a good picture among the first n: it may have come earlier."""


def answer(p):
    c = p["good"] / p["of"]
    n = p["n"]
    return {"first": 1 - (1 - c) ** n}
