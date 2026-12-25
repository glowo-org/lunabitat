import math
from fractions import Fraction


def covariance(P):
    """The mean and the covariance matrix C = X^T X / N of the rows of P, in fractions."""
    n = len(P)
    mean = [Fraction(sum(r[k] for r in P), n) for k in (0, 1)]
    X = [[r[0] - mean[0], r[1] - mean[1]] for r in P]
    return mean, [[sum(r[i] * r[j] for r in X) / n for j in (0, 1)] for i in (0, 1)]


def eigen(C):
    """The eigenvalues of the symmetric C, larger first, and a unit eigenvector of each."""
    (a, b), (_, c) = C
    mid, half = (a + c) / 2, math.sqrt(float((a - c) ** 2 + 4 * b * b)) / 2
    l1, l2 = float(mid) + half, float(mid) - half
    size = math.hypot(float(b), l1 - float(a))
    q1 = [float(b) / size, (l1 - float(a)) / size]
    return l1, l2, q1, [-q1[1], q1[0]]


def whitening(C):
    """W = C^(-1/2): the eigenvectors of C, with 1 / sqrt(lambda) where C has lambda."""
    l1, l2, q1, q2 = eigen(C)
    return [[q1[i] * q1[j] / math.sqrt(l1) + q2[i] * q2[j] / math.sqrt(l2) for j in (0, 1)] for i in (0, 1)]


def answer(p):
    """W, and for each pixel the squared length of W (pixel - mean)."""
    mean, C = covariance(p["P"])
    W = whitening(C)
    m2 = []
    for x in (p["g"], p["h"]):
        d = [x[i] - float(mean[i]) for i in (0, 1)]
        z = [W[i][0] * d[0] + W[i][1] * d[1] for i in (0, 1)]
        m2.append(z[0] ** 2 + z[1] ** 2)
    return {"W": W, "m2": m2}
