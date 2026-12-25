# The score taken from the pixel itself, not from the pixel as seen from the mean.
import math
from fractions import Fraction


def covariance(P):
    """The mean and the covariance matrix C = X^T X / N of the rows of P."""
    n = len(P)
    mean = [Fraction(sum(r[k] for r in P), n) for k in (0, 1)]
    X = [[r[0] - mean[0], r[1] - mean[1]] for r in P]
    return mean, [[sum(r[i] * r[j] for r in X) / n for j in (0, 1)] for i in (0, 1)]


def eigen(C):
    """The eigenvalues of the symmetric C, larger first, and a unit eigenvector of each: q1 with a
    positive first entry, q2 = q1 turned by a right angle."""
    a, b, c = float(C[0][0]), float(C[0][1]), float(C[1][1])
    half = math.sqrt((a - c) ** 2 + 4 * b * b) / 2
    l1, l2 = (a + c) / 2 + half, (a + c) / 2 - half
    size = math.hypot(b, l1 - a)
    q1 = [b / size, (l1 - a) / size]
    q1 = [-v for v in q1] if q1[0] < 0 else q1
    return l1, l2, q1, [-q1[1], q1[0]]


def along(mean, pix, d, origin=False):
    """The pixel dropped onto the line along the unit vector d, through the mean or through (0, 0)."""
    m = [0.0, 0.0] if origin else [float(v) for v in mean]
    z = d[0] * (pix[0] - m[0]) + d[1] * (pix[1] - m[1])
    return [m[i] + z * d[i] for i in (0, 1)]


def unit(v):
    size = math.hypot(float(v[0]), float(v[1]))
    return [float(x) / size for x in v]


def answer(p):
    mean, C = covariance(p["P"])
    l1, l2, q1, _ = eigen(C)
    z = q1[0] * p["pix"][0] + q1[1] * p["pix"][1]
    return {"pc1": q1, "share": l1 / (l1 + l2), "back": [float(mean[i]) + z * q1[i] for i in (0, 1)]}
