# The table is not centred: the eigenvectors of P^T P / N. The first one points from the grey at (0, 0)
# towards the mean of the cloud, and its "variance" and its share count the distance from the grey.
import math


def covariance(P, centre=True):
    n = len(P)
    mean = [sum(r[k] for r in P) / n for k in (0, 1)] if centre else [0, 0]
    X = [[r[0] - mean[0], r[1] - mean[1]] for r in P]
    return [[sum(r[i] * r[j] for r in X) / n for j in (0, 1)] for i in (0, 1)]


def eigen(C):
    """The eigenvalues of a symmetric 2x2 matrix, larger first, each with an eigenvector (not of length 1)."""
    (a, b), (_, c) = C
    root = math.sqrt((a - c) ** 2 + 4 * b * b)
    if b == 0:                          # a diagonal matrix: the axes
        return sorted([(a, [1, 0]), (c, [0, 1])], reverse=True)
    return [(lam, [b, lam - a]) for lam in ((a + c + root) / 2, (a + c - root) / 2)]


def unit(v):
    size = math.hypot(*v)
    return [v[0] / size, v[1] / size]


def answer(p):
    (lam1, v1), (lam2, _) = eigen(covariance(p["cloud"]["P"], centre=False))
    return {"pc1": unit(v1), "var1": lam1, "share": lam1 / (lam1 + lam2)}
