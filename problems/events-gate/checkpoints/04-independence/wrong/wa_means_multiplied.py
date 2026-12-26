"""Takes the plain mean of the two scores of each model, and multiplies the means."""


def answer(p):
    h, c = p["b_leaked"] / 100, p["b_clean"] / 100
    on, off = p["right_leaked"] / p["leaked"], (p["right"] - p["right_leaked"]) / (p["n"] - p["leaked"])
    return {"both": (on + off) / 2 * (h + c) / 2, "second": (h + c) / 2}
