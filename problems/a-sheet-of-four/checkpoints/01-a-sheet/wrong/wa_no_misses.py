"""Counts the orders, but forgets that the other pictures must be bad."""
from math import comb


def answer(p):
    c = p["good"] / p["of"]
    k = p["k"]
    return {"sheet": comb(4, k) * c**k}
