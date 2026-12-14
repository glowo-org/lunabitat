# Elimination stopped where "Three Matches, One Affine Map" stopped it: zeros below the pivots
# only. Every pivot is scaled to 1, but the entries above the pivots are left: an echelon form,
# not the reduced one.
from fractions import Fraction


def answer(p):
    E = [[Fraction(v) for v in row] for row in p["A"]]
    m, n = len(E), len(E[0])
    r = 0
    for c in range(n):
        if r == m:
            break
        i = next((i for i in range(r, m) if E[i][c] != 0), None)
        if i is None:
            continue
        E[r], E[i] = E[i], E[r]
        E[r] = [x / E[r][c] for x in E[r]]
        for i in range(r + 1, m):  # below only
            f = E[i][c]
            E[i] = [x - f * y for x, y in zip(E[i], E[r])]
        r += 1
    return {"R": [[float(v) for v in row] for row in E]}
