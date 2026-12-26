"""Counts the questions that at least one of the models gets right."""


def answer(p):
    a, h, c = p["leaked"] / p["n"], p["b_leaked"] / 100, p["b_clean"] / 100
    on, off = p["right_leaked"] / p["leaked"], (p["right"] - p["right_leaked"]) / (p["n"] - p["leaked"])
    both = a * on * h + (1 - a) * off * c
    r = a * on + (1 - a) * off
    s = a * h + (1 - a) * c
    return {"both": r + s - both, "second": both / r}
