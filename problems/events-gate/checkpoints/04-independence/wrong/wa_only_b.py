"""Gives the score of B on the whole test: no model looks at the other, so A should tell nothing about B."""


def answer(p):
    a, h, c = p["leaked"] / p["n"], p["b_leaked"] / 100, p["b_clean"] / 100
    on, off = p["right_leaked"] / p["leaked"], (p["right"] - p["right_leaked"]) / (p["n"] - p["leaked"])
    both = a * on * h + (1 - a) * off * c
    s = a * h + (1 - a) * c
    return {"both": both, "second": s}
