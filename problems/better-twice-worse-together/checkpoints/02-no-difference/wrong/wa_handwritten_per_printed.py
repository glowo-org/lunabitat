"""Handwritten pages for each printed one, not as a share of all pages."""
from fractions import Fraction as F


def answer(p):
    (a1, a2), (b1, b2), h = p["A"], p["B"], F(p["b_hand"], 100)
    of_b = (1 - h) * b1 + h * b2
    mix = (a1 - of_b) / (a1 - a2)
    return {"mix": float(mix / (1 - mix))}
