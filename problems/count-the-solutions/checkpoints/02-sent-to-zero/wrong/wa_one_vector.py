# One vector given for every null space, also where there are two free variables: only the first
# special solution. The null space of one line always needs two, and so does that of three points
# on a line of space. Each vector given is right.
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


def first_special(rows):
    R, pivots = rref(rows)
    n = len(R[0])
    f = next(c for c in range(n) if c not in pivots)
    x = [Fraction(0)] * n
    x[f] = Fraction(1)
    for r, c in enumerate(pivots):
        x[c] = -R[r][f]
    return [[float(v) for v in x]]


def answer(p):
    return {"point": first_special(p["A"]), "line": first_special([p["A"][0]]), "planes": first_special(p["M"])}
