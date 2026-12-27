"""The overall share of B as the plain mean of its two shares."""
from fractions import Fraction as F


def answer(p):
    (a1, a2), (b1, b2) = p["A"], p["B"]
    return {"mix": float((a1 - F(b1 + b2, 2)) / (a1 - a2))}
