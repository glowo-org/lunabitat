"""Multiplies shares of the whole test within each group, so the share of the group counts twice."""


def answer(p):
    a, h, c = p["leaked"] / p["n"], p["b_leaked"] / 100, p["b_clean"] / 100
    on, off = p["right_leaked"] / p["leaked"], (p["right"] - p["right_leaked"]) / (p["n"] - p["leaked"])
    r = a * on + (1 - a) * off
    both = (a * on) * (a * h) + ((1 - a) * off) * ((1 - a) * c)
    return {"both": both, "second": both / r}
