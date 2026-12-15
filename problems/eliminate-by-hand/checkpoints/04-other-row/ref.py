from fractions import Fraction


def lu(M):
    """M = L U by elimination without row exchanges: L has ones on its diagonal and the multiplier
    l_ij, as it was subtracted, in row i and column j; U is what the elimination ends with."""
    n = len(M)
    U = [[Fraction(v) for v in row] for row in M]
    L = [[Fraction(int(i == j)) for j in range(n)] for i in range(n)]
    for j in range(n):
        for i in range(j + 1, n):
            L[i][j] = U[i][j] / U[j][j]
            U[i] = [v - L[i][j] * t for v, t in zip(U[i], U[j])]
    return L, U


def forward_substitution(L, b):
    """L z = b from the first row down."""
    z = []
    for i in range(len(L)):
        z.append((b[i] - sum(L[i][k] * z[k] for k in range(i))) / L[i][i])
    return z


def back_substitution(U, z):
    """U w = z from the last row up."""
    n = len(U)
    w = [Fraction(0)] * n
    for i in reversed(range(n)):
        w[i] = (z[i] - sum(U[i][k] * w[k] for k in range(i + 1, n))) / U[i][i]
    return w


def answer(p):
    L, U = lu(p["M"])
    z = forward_substitution(L, p["ys"])
    w = back_substitution(U, z)
    return {"L": [[float(v) for v in row] for row in L], "z": [float(v) for v in z], "def": [float(v) for v in w]}
