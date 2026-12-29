"""The chance of one certain sheet: the places of the good pictures are fixed."""


def answer(p):
    c = p["good"] / p["of"]
    k = p["k"]
    return {"sheet": c**k * (1 - c) ** (4 - k)}
