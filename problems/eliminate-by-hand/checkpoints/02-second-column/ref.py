from fractions import Fraction


def eliminate(M):
    """Elimination without row exchanges or rescaling: column by column, row i - l_ij row j for
    every row i below row j. Returns the multipliers (l[i][j], 0 elsewhere) and U."""
    n = len(M)
    U = [[Fraction(v) for v in row] for row in M]
    l = [[Fraction(0)] * n for _ in range(n)]
    for j in range(n):
        for i in range(j + 1, n):
            l[i][j] = U[i][j] / U[j][j]  # the entry to clear over the pivot, as the matrix stands now
            U[i] = [v - l[i][j] * t for v, t in zip(U[i], U[j])]
    return l, U


def answer(p):
    l, U = eliminate(p["M"])
    return {"l32": float(l[2][1]), "U": [[float(v) for v in row] for row in U]}
