"""Leaves out the factor 100: an IoU from 0 to 1."""


def answer(p):
    c = p["c"][0] / p["c"][1]
    return {"w1": 2 / c}
