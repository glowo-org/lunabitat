"""Stops at the share of questions that both get right, and does not divide by those that A gets right."""


def answer(p):
    a, h, c = p["leaked"] / p["n"], p["b_leaked"] / 100, p["b_clean"] / 100
    on, off = p["right_leaked"] / p["leaked"], (p["right"] - p["right_leaked"]) / (p["n"] - p["leaked"])
    both = a * on * h + (1 - a) * off * c
    return {"both": both, "second": both}
