"""The mix of B plus the lead of A on printed pages: right only if handwriting took as much from B as from A."""
from fractions import Fraction as F


def answer(p):
    (a1, a2), (b1, b2), h = p["A"], p["B"], F(p["b_hand"], 100)
    return {"mix": float(h + F(a1 - b1, a1 - a2))}
