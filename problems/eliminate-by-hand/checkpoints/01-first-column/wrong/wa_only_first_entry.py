# The two zeros written into column 1 and the rest of rows 2 and 3 left as they were: the
# subtraction not carried along the row. The multipliers are right.
from fractions import Fraction


def answer(p):
    M = p["M"]
    l21, l31 = Fraction(M[1][0], M[0][0]), Fraction(M[2][0], M[0][0])
    M1 = [M[0], [0, M[1][1], M[1][2]], [0, M[2][1], M[2][2]]]
    return {"l21": float(l21), "l31": float(l31), "M1": M1}
