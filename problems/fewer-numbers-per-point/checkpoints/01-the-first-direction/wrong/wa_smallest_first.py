# The eigenpair that np.linalg.eigh lists first is taken for the first principal direction: it is the
# one of the smallest eigenvalue, so the direction, the variance and the share are those of q_2.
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
    (lam1, _), (lam2, v2) = eigen(covariance(p["cloud"]["P"]))
    return {"pc1": unit(v2), "var1": lam2, "share": lam2 / (lam1 + lam2)}
