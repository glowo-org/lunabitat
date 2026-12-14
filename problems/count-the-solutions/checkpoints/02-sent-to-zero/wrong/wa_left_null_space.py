# For the three lines: the null space of the transpose of A in place of that of A. Its vector y
# says which combination y1 l1 + y2 l2 + y3 l3 of the lines is zero, not which point is on them.
# The other two fields are right (their transposes have no null space to offer).
from fractions import Fraction


def rref(rows):
    R = [[Fraction(v) for v in row] for row in rows]
    m, n = len(R), len(R[0])
    pivots = []
    for c in range(n):
        r = len(pivots)
        if r == m:
            break
        i = next((i for i in range(r, m) if R[i][c] != 0), None)
        if i is None:
            continue
        R[r], R[i] = R[i], R[r]
        R[r] = [x / R[r][c] for x in R[r]]
        for i in range(m):
            if i != r:
                f = R[i][c]
                R[i] = [x - f * y for x, y in zip(R[i], R[r])]
        pivots.append(c)
    return R, pivots


def null_space(rows):
    R, pivots = rref(rows)
    n = len(R[0])
    basis = []
    for f in (c for c in range(n) if c not in pivots):
        x = [Fraction(0)] * n
        x[f] = Fraction(1)
        for r, c in enumerate(pivots):
            x[c] = -R[r][f]
        basis.append([float(v) for v in x])
    return basis


def answer(p):
    A = p["A"]
    transpose = [list(col) for col in zip(*A)]
    return {"point": null_space(transpose), "line": null_space([A[0]]), "planes": null_space(p["M"])}
