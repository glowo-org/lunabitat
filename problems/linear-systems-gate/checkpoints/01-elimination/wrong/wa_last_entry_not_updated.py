"""L is right, but on the paper the second step writes its zero into row 3 and leaves the last
entry of that row as the first step left it: the subtraction is not carried along the row. That
entry then serves as the third pivot, and the row of the warp comes out of the back substitution
wrong, from its last number up."""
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
    after_first = K[2][2] - L[2][0] * K[0][2]
    stale = [U[0], U[1], [U[2][0], U[2][1], after_first]]
    w = [Fraction(0)] * 3
    for i in (2, 1, 0):
        w[i] = (z[i] - sum(stale[i][k] * w[k] for k in range(i + 1, 3))) / stale[i][i]
    return form(L, w)
