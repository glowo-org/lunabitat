"""The chance that none of the first n pictures is good."""


def answer(p):
    c = p["good"] / p["of"]
    n = p["n"]
    return {"first": (1 - c) ** n}
