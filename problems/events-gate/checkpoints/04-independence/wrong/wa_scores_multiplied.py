"""Multiplies the scores of the whole test, as if the two models had no common cause."""


def answer(p):
    a, h, c = p["leaked"] / p["n"], p["b_leaked"] / 100, p["b_clean"] / 100
    on, off = p["right_leaked"] / p["leaked"], (p["right"] - p["right_leaked"]) / (p["n"] - p["leaked"])
    r = a * on + (1 - a) * off
    s = a * h + (1 - a) * c
    return {"both": r * s, "second": s}
