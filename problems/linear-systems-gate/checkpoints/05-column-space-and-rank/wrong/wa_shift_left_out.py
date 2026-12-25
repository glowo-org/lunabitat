"""The last column of the matrix, the one that carries the shift, is left out of the count. The
basis is right.

Three points on a line (the attempts whose checkpoint 4 had a flat estimate): row 3 of K is taken
for x3 / x1 times row 1, as its first two entries say, so k is that multiple of the first x'.
The last entry of row 3, 1, is not that multiple of 1.

A flat estimate (the attempts whose checkpoint 4 had three points on a line): the outputs are
taken for the multiples of the first column, so k is the given coordinate times the ratio of
that column's entries. The outputs are the last column plus such a multiple."""
from fractions import Fraction


def eliminate(rows, sides=()):
    U = [[Fraction(v) for v in row] for row in rows]
    Z = [[Fraction(v) for v in side] for side in sides]
    m, n = len(U), len(U[0])
    pivots = []
    for c in range(n):
        r = len(pivots)
        if r == m:
            break
        i = next((i for i in range(r, m) if U[i][c] != 0), None)
        if i is None:
            continue
        U[r], U[i] = U[i], U[r]
        for z in Z:
            z[r], z[i] = z[i], z[r]
        for i in range(r + 1, m):
            f = U[i][c] / U[r][c]
            U[i] = [x - f * y for x, y in zip(U[i], U[r])]
            for z in Z:
                z[i] -= f * z[r]
        pivots.append(c)
    return U, pivots, Z


def reached_for(rows, rhs):
    j = rhs.index("k")
    fixed = [0 if v == "k" else v for v in rhs]
    unit = [int(i == j) for i in range(len(rhs))]
    _, pivots, (fixed, unit) = eliminate(rows, (fixed, unit))
    (value,) = {-fixed[i] / unit[i] for i in range(len(pivots), len(rows)) if unit[i] != 0}
    return value


def column_space(rows):
    _, pivots, _ = eliminate(rows)
    return [[Fraction(row[c]) for row in rows] for c in pivots]


def answer(p):
    third = p["third"]
    M, rhs = third["matrix"], third["rhs"]
    if p["case"] == "landings":
        k = Fraction(M[2][0], M[0][0]) * rhs[0]
    else:
        k = Fraction(M[1][0], M[0][0]) * rhs[0]
    return {"reach": [[float(v) for v in vec] for vec in column_space(M)], "k": float(k)}
