"""The share of printed pages, not of handwritten ones."""
from fractions import Fraction as F


def answer(p):
    (a1, a2), (b1, b2), h = p["A"], p["B"], F(p["b_hand"], 100)
    of_b = (1 - h) * b1 + h * b2
    return {"mix": float((of_b - a2) / (a1 - a2))}
