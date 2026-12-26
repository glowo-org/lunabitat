"""Adds the products of both groups without the share of each group."""


def answer(p):
    a, h, c = p["leaked"] / p["n"], p["b_leaked"] / 100, p["b_clean"] / 100
    on, off = p["right_leaked"] / p["leaked"], (p["right"] - p["right_leaked"]) / (p["n"] - p["leaked"])
    r = a * on + (1 - a) * off
    both = on * h + off * c
    return {"both": both, "second": both / r}
