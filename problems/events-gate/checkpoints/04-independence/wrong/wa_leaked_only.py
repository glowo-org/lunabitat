"""Follows the path through the leaked questions only."""


def answer(p):
    a, h, c = p["leaked"] / p["n"], p["b_leaked"] / 100, p["b_clean"] / 100
    on, off = p["right_leaked"] / p["leaked"], (p["right"] - p["right_leaked"]) / (p["n"] - p["leaked"])
    r = a * on + (1 - a) * off
    return {"both": a * on * h, "second": a * on * h / r}
