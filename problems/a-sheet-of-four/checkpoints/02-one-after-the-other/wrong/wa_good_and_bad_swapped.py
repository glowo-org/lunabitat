"""Takes the chance of a good picture for the bad ones, and the other way round."""


def answer(p):
    c = p["good"] / p["of"]
    n = p["n"]
    return {"first": c ** (n - 1) * (1 - c)}
