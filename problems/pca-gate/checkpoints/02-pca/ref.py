import math
from fractions import Fraction


def covariance(P):
    """The mean and the covariance matrix C = X^T X / N of the rows of P, in fractions."""
    n = len(P)
    mean = [Fraction(sum(r[k] for r in P), n) for k in (0, 1)]
    X = [[r[0] - mean[0], r[1] - mean[1]] for r in P]
    return mean, [[sum(r[i] * r[j] for r in X) / n for j in (0, 1)] for i in (0, 1)]


def eigen(C):
    """The eigenvalues of the symmetric C, larger first, and an eigenvector of each: for the larger
    one a vector that the first row of C - l1 I sends to 0, for the smaller one that vector turned by
    a right angle."""
    (a, b), (_, c) = C
    mid, half = (a + c) / 2, math.sqrt(float((a - c) ** 2 + 4 * b * b)) / 2
    l1, l2 = float(mid) + half, float(mid) - half
    v1 = [float(b), l1 - float(a)]
    return l1, l2, v1, [-v1[1], v1[0]]


def unit(v):
    size = math.hypot(*v)
    return [x / size for x in v]


def answer(p):
    """q_1 is the unit eigenvector of C for its largest eigenvalue; its share is that eigenvalue over
    the sum of both; the rebuilt pixel is the mean plus the score q_1 . (p - mean) times q_1."""
    mean, C = covariance(p["P"])
    l1, l2, v1, _ = eigen(C)
    q1 = unit(v1)
    d = [p["pix"][i] - float(mean[i]) for i in (0, 1)]
    z = q1[0] * d[0] + q1[1] * d[1]
    return {"pc1": q1, "share": l1 / (l1 + l2), "back": [float(mean[i]) + z * q1[i] for i in (0, 1)]}
