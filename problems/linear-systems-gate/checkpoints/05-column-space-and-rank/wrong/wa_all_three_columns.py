"""The matrix is taken to have rank 3: all three of its columns are given as the basis. They are
not independent, so they are no basis. k is right."""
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


def answer(p):
    third = p["third"]
    M = third["matrix"]
    basis = [[row[c] for row in M] for c in range(len(M[0]))]
    return {"reach": [[float(v) for v in vec] for vec in basis], "k": float(reached_for(M, third["rhs"]))}
