# Divided by N - 1, as np.cov does unless it is told ddof=0.
from fractions import Fraction


def covariance(P):
    """The mean and the covariance matrix C = X^T X / N of the rows of P."""
    n = len(P)
    mean = [Fraction(sum(r[k] for r in P), n) for k in (0, 1)]
    X = [[r[0] - mean[0], r[1] - mean[1]] for r in P]
    return mean, [[sum(r[i] * r[j] for r in X) / n for j in (0, 1)] for i in (0, 1)]


def floats(mean, C):
    return {"mean": [float(v) for v in mean], "C": [[float(v) for v in row] for row in C]}


def answer(p):
    n = len(p["P"])
    mean, C = covariance(p["P"])
    return floats(mean, [[v * n / (n - 1) for v in row] for row in C])
