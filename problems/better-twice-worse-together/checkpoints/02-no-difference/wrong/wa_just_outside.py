"""The right mix, 0.0003 too large: just outside what the form lets pass."""
from fractions import Fraction as F


def answer(p):
    (a1, a2), (b1, b2), h = p["A"], p["B"], F(p["b_hand"], 100)
    of_b = (1 - h) * b1 + h * b2
    mix = (a1 - of_b) / (a1 - a2)
    return {"mix": float(mix) + 0.0003}
