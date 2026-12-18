from fractions import Fraction


def normal_equations(A, b):
    """A^T A and A^T b."""
    n = len(A[0])
    N = [[sum(Fraction(row[i]) * row[j] for row in A) for j in range(n)] for i in range(n)]
    r = [sum(Fraction(row[i]) * y for row, y in zip(A, b)) for i in range(n)]
    return N, r


def solve(N, r):
    """Elimination, then back substitution (A^T A needs no row exchange when the columns of A are independent)."""
    n = len(N)
    M = [row[:] + [t] for row, t in zip(N, r)]
    for k in range(n):
        for i in range(k + 1, n):
            l = M[i][k] / M[k][k]
            M[i] = [x - l * y for x, y in zip(M[i], M[k])]
    x = [Fraction(0)] * n
    for k in reversed(range(n)):
        x[k] = (M[k][n] - sum(M[k][j] * x[j] for j in range(k + 1, n))) / M[k][k]
    return x


def answer(p):
    A = [[x, y, 1] for x, y in p["pix"]]  # one row per sample, one column per unknown: (u, v, h)
    u, v, h = solve(*normal_equations(A, p["dis"]))
    qx, qy = p["Q"]
    return {"plane": [float(u), float(v), float(h)], "d": float(u * qx + v * qy + h)}
