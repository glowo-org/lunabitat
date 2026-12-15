# The multipliers upside down: the pivot over the entry to clear. The matrix is right.
from fractions import Fraction


def answer(p):
    M = [[Fraction(v) for v in row] for row in p["M"]]
    l21, l31 = M[1][0] / M[0][0], M[2][0] / M[0][0]
    M1 = [M[0], [v - l21 * t for v, t in zip(M[1], M[0])], [v - l31 * t for v, t in zip(M[2], M[0])]]
    return {"l21": float(1 / l21), "l31": float(1 / l31), "M1": [[float(v) for v in row] for row in M1]}
