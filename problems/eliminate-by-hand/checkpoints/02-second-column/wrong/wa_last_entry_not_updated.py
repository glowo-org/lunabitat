# The second step writes a zero into row 3, column 2 and leaves the last entry of row 3 as the
# first step left it: the subtraction not carried along the row. The multiplier is right.
from fractions import Fraction


def answer(p):
    M = [[Fraction(v) for v in row] for row in p["M"]]
    l21, l31 = M[1][0] / M[0][0], M[2][0] / M[0][0]
    row2 = [v - l21 * t for v, t in zip(M[1], M[0])]
    row3 = [v - l31 * t for v, t in zip(M[2], M[0])]
    l32 = row3[1] / row2[1]
    U = [M[0], row2, [0, 0, row3[2]]]
    return {"l32": float(l32), "U": [[float(v) for v in row] for row in U]}
