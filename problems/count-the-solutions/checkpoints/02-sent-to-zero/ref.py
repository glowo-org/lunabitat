from fractions import Fraction


def rref(rows):
    """The reduced row echelon form and its pivot columns."""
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
    """The special solutions: one per free variable, that variable 1 and the other free ones 0;
    each pivot variable is then minus the entry of its row in the free column."""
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
    return {"point": null_space(p["A"]), "line": null_space([p["A"][0]]), "planes": null_space(p["M"])}
