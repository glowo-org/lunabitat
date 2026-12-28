from math import comb


def answer(p):
    c = p["good"] / p["of"]
    k = p["k"]
    return {"sheet": comb(4, k) * c**k * (1 - c) ** (4 - k)}
