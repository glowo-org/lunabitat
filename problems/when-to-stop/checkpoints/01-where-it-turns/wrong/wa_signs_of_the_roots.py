"""Reads the turning points off the factors (t - 4)(t - 10) with the wrong sign: -4 and -10."""


def answer(p):
    half, product = p["B"] / 3, p["C"] / 3
    root = (half**2 - product) ** 0.5
    return {"valley": root - half, "hump": -half - root}
