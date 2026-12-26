"""Goes on with the scores of A, where the question is about B."""


def answer(p):
    a, h, c = p["leaked"] / p["n"], p["b_leaked"] / 100, p["b_clean"] / 100
    on, off = p["right_leaked"] / p["leaked"], (p["right"] - p["right_leaked"]) / (p["n"] - p["leaked"])
    both = a * on * h + (1 - a) * off * c
    r = a * on + (1 - a) * off
    leak = a * on / r
    return {"both": both, "second": leak * on + (1 - leak) * off}
