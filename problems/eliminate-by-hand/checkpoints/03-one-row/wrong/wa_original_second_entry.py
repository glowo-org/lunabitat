# The third entry of z is made with the second entry of x' as the page gives it, not with that
# entry as the first step left it: z3 = x3' - l31 x1' - l32 x2'. The back substitution is correct.
from fractions import Fraction


def answer(p):
    M = [[Fraction(v) for v in row] for row in p["M"]]
    x = [Fraction(v) for v in p["xs"]]
    l21, l31 = M[1][0] / M[0][0], M[2][0] / M[0][0]
    row2 = [v - l21 * t for v, t in zip(M[1], M[0])]
    row3 = [v - l31 * t for v, t in zip(M[2], M[0])]
    l32 = row3[1] / row2[1]
    U = [M[0], row2, [v - l32 * t for v, t in zip(row3, row2)]]
    z = [x[0], x[1] - l21 * x[0], x[2] - l31 * x[0] - l32 * x[1]]
    w = [Fraction(0)] * 3
    for i in (2, 1, 0):
        w[i] = (z[i] - sum(U[i][k] * w[k] for k in range(i + 1, 3))) / U[i][i]
    return {"z": [float(v) for v in z], "abc": [float(v) for v in w]}
