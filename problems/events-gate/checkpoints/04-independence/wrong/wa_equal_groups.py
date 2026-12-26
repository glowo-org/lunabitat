"""Counts leaked and clean questions as equally common."""


def answer(p):
    a, h, c = p["leaked"] / p["n"], p["b_leaked"] / 100, p["b_clean"] / 100
    on, off = p["right_leaked"] / p["leaked"], (p["right"] - p["right_leaked"]) / (p["n"] - p["leaked"])
    r = (on + off) / 2
    both = (on * h + off * c) / 2
    return {"both": both, "second": both / r}
