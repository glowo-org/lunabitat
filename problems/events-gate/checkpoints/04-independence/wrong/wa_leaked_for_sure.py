"""Takes the right answer of A as a proof of a leak."""


def answer(p):
    a, h, c = p["leaked"] / p["n"], p["b_leaked"] / 100, p["b_clean"] / 100
    on, off = p["right_leaked"] / p["leaked"], (p["right"] - p["right_leaked"]) / (p["n"] - p["leaked"])
    both = a * on * h + (1 - a) * off * c
    return {"both": both, "second": h}
