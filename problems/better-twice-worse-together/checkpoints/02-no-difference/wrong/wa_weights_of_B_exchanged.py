"""The two weights of B exchanged."""
from fractions import Fraction as F


def answer(p):
    (a1, a2), (b1, b2), h = p["A"], p["B"], F(p["b_hand"], 100)
    of_b = h * b1 + (1 - h) * b2
    return {"mix": float((a1 - of_b) / (a1 - a2))}
