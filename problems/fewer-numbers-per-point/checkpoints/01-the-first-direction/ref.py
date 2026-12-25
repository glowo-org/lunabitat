import math


def covariance(P):
    """The mean of the rows of P, the centred table and C = X^T X / N."""
    n = len(P)
    mean = [sum(r[k] for r in P) / n for k in (0, 1)]
    X = [[r[0] - mean[0], r[1] - mean[1]] for r in P]
    C = [[sum(r[i] * r[j] for r in X) / n for j in (0, 1)] for i in (0, 1)]
    return mean, X, C


def eigen(C):
    """The eigenvalues of a symmetric 2x2 matrix, larger first, each with its unit eigenvector."""
    (a, b), (_, c) = C
    root = math.sqrt((a - c) ** 2 + 4 * b * b)
    out = []
    for lam in ((a + c + root) / 2, (a + c - root) / 2):
        x, y = b, lam - a                   # the first row of C - lam I is (a - lam, b)
        size = math.hypot(x, y)
        out.append((lam, [x / size, y / size]))
    return out


def answer(p):
    _, _, C = covariance(p["cloud"]["P"])
    (lam1, q1), (lam2, _) = eigen(C)
    return {"pc1": q1, "var1": lam1, "share": lam1 / (lam1 + lam2)}
