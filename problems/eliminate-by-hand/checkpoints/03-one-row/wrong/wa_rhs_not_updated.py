# The matrix is eliminated and the right-hand side is left as the page gives it: z = x', and
# U w = x' is solved by a correct back substitution.
from fractions import Fraction


def answer(p):
    U = [[Fraction(v) for v in row] for row in p["M"]]
    for j in range(3):
        for i in range(j + 1, 3):
            l = U[i][j] / U[j][j]
            U[i] = [v - l * t for v, t in zip(U[i], U[j])]
    z = [Fraction(v) for v in p["xs"]]
    w = [Fraction(0)] * 3
    for i in (2, 1, 0):
        w[i] = (z[i] - sum(U[i][k] * w[k] for k in range(i + 1, 3))) / U[i][i]
    return {"z": [float(v) for v in z], "abc": [float(v) for v in w]}
