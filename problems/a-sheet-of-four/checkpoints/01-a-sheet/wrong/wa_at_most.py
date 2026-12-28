"""Reads "exactly k" as "at most k"."""
from math import comb


def answer(p):
    c = p["good"] / p["of"]
    k = p["k"]
    return {"sheet": sum(comb(4, i) * c**i * (1 - c) ** (4 - i) for i in range(k + 1))}
