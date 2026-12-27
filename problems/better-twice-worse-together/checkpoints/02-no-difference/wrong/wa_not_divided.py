"""How far A has to come down, not divided by what a whole test of handwriting takes from it."""
from fractions import Fraction as F


def answer(p):
    (a1, a2), (b1, b2), h = p["A"], p["B"], F(p["b_hand"], 100)
    of_b = (1 - h) * b1 + h * b2
    return {"mix": float((a1 - of_b) / 100)}
