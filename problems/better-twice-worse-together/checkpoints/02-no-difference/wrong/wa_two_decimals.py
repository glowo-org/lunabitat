"""The right mix, rounded to two decimals."""
from fractions import Fraction as F


def answer(p):
    (a1, a2), (b1, b2), h = p["A"], p["B"], F(p["b_hand"], 100)
    of_b = (1 - h) * b1 + h * b2
    return {"mix": round(float((a1 - of_b) / (a1 - a2)), 2)}
