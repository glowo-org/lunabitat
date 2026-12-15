from fractions import Fraction


def eliminate(M, b):
    """Elimination without row exchanges on the matrix and its right-hand side together: every
    row operation is done on both. Returns U and the right-hand side as it ends."""
    n = len(M)
    U = [[Fraction(v) for v in row] for row in M]
    z = [Fraction(v) for v in b]
    for j in range(n):
        for i in range(j + 1, n):
            l = U[i][j] / U[j][j]
            U[i] = [v - l * t for v, t in zip(U[i], U[j])]
            z[i] -= l * z[j]
    return U, z


def back_substitution(U, z):
    """U w = z from the last row up: each row has one unknown left once those below are known."""
    n = len(U)
    w = [Fraction(0)] * n
    for i in reversed(range(n)):
        w[i] = (z[i] - sum(U[i][k] * w[k] for k in range(i + 1, n))) / U[i][i]
    return w


def answer(p):
    U, z = eliminate(p["M"], p["xs"])
    return {"z": [float(v) for v in z], "abc": [float(v) for v in back_substitution(U, z)]}
