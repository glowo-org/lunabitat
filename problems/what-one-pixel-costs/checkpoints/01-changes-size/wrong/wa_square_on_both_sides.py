"""Keeps IoU = s^2 when the object is the larger one, where that is more than 1."""


def answer(p):
    k = p["k"][0] / p["k"][1]
    return {"shrunk": 2 * p["s0"], "grown": 2 * p["g"], "s1": k / 2}
