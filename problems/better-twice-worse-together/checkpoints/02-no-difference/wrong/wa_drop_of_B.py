"""Divided by the difference of the two shares of B, not of A."""
from fractions import Fraction as F


def answer(p):
    (a1, a2), (b1, b2), h = p["A"], p["B"], F(p["b_hand"], 100)
    of_b = (1 - h) * b1 + h * b2
    return {"mix": float((a1 - of_b) / (b1 - b2))}
