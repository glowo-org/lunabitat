import math


def first_layer(A):
    """The eigenvalues of A A^T (larger first) and the first layer u1 u1^T A, for a patch of two rows."""
    g11 = sum(v * v for v in A[0])
    g22 = sum(v * v for v in A[1])
    g12 = sum(x * y for x, y in zip(A[0], A[1]))
    root = math.sqrt((g11 - g22) ** 2 + 4 * g12 * g12)
    lam1, lam2 = (g11 + g22 + root) / 2, (g11 + g22 - root) / 2
    x, y = g12, lam1 - g11              # (A A^T - lam1 I) u = 0
    n = x * x + y * y
    P = [[x * x / n, x * y / n], [x * y / n, y * y / n]]   # u1 u1^T
    A1 = [[P[i][0] * A[0][j] + P[i][1] * A[1][j] for j in range(len(A[0]))] for i in range(2)]
    return lam1, lam2, A1


def answer(p):
    lam1, lam2, A1 = first_layer(p["photo"]["A"])
    return {"A1": A1, "err2": lam2, "kept": lam1 / (lam1 + lam2)}
