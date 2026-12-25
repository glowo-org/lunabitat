# d^T C^-1 d multiplied out with the entry beside the diagonal counted once, not twice.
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


def whitening(C):
    """W = C^(-1/2)."""
    l1, l2, q1, q2 = eigen(C)
    return [[q1[i] * q1[j] / math.sqrt(l1) + q2[i] * q2[j] / math.sqrt(l2) for j in (0, 1)] for i in (0, 1)]


def offsets(p, mean):
    return [[x[i] - float(mean[i]) for i in (0, 1)] for x in (p["g"], p["h"])]


def length2(W, d):
    z = [W[i][0] * d[0] + W[i][1] * d[1] for i in (0, 1)]
    return z[0] ** 2 + z[1] ** 2


def inverse(C):
    a, b, c = float(C[0][0]), float(C[0][1]), float(C[1][1])
    det = a * c - b * b
    return [[c / det, -b / det], [-b / det, a / det]]


def answer(p):
    mean, C = covariance(p["P"])
    V = inverse(C)
    return {"W": whitening(C),
            "m2": [V[0][0] * d[0] ** 2 + V[0][1] * d[0] * d[1] + V[1][1] * d[1] ** 2 for d in offsets(p, mean)]}
