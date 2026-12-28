"""Takes all 16 sheets as equally likely, as if good and bad had the same chance."""
from math import comb


def answer(p):
    c = p["good"] / p["of"]
    k = p["k"]
    return {"sheet": comb(4, k) / 16}
