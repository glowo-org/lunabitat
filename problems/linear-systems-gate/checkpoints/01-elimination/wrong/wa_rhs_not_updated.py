"""L is right, and so is U on the paper, but the right-hand side is left as the matches gave it:
back substitution runs on U and the untouched column, as if the row operations had nothing to do
with it."""
from fractions import Fraction


def right(p):
    K = [[Fraction(x), Fraction(y), Fraction(1)] for x, y in p["src"]]
    h = [Fraction(q[0 if p["which"] == "x" else 1]) for q in p["dst"]]
    U, L, z = [row[:] for row in K], [[Fraction(int(i == j)) for j in range(3)] for i in range(3)], h[:]
    for j in range(3):
        for i in range(j + 1, 3):
            L[i][j] = U[i][j] / U[j][j]
            U[i] = [v - L[i][j] * t for v, t in zip(U[i], U[j])]
            z[i] -= L[i][j] * z[j]
    r = [Fraction(0)] * 3
    for i in (2, 1, 0):
        r[i] = (z[i] - sum(U[i][k] * r[k] for k in range(i + 1, 3))) / U[i][i]
    return K, h, L, U, z, r


def form(L, r):
    return {"L": [[float(v) for v in row] for row in L], "row": [float(v) for v in r]}


def answer(p):
    K, h, L, U, z, r = right(p)
    w = [Fraction(0)] * 3
    for i in (2, 1, 0):
        w[i] = (h[i] - sum(U[i][k] * w[k] for k in range(i + 1, 3))) / U[i][i]
    return form(L, w)
