"""Starts from the leaks after a right answer of B, found one checkpoint before, not after one of A."""


def answer(p):
    a, h, c = p["leaked"] / p["n"], p["b_leaked"] / 100, p["b_clean"] / 100
    on, off = p["right_leaked"] / p["leaked"], (p["right"] - p["right_leaked"]) / (p["n"] - p["leaked"])
    both = a * on * h + (1 - a) * off * c
    leak = a * h / (a * h + (1 - a) * c)
    return {"both": both, "second": leak * h + (1 - leak) * c}
