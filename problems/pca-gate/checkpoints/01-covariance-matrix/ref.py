from fractions import Fraction


def answer(p):
    """The mean of each column of P; then X = P - mean, row by row, and C = X^T X / N."""
    P = p["P"]
    n = len(P)
    mean = [Fraction(sum(r[k] for r in P), n) for k in (0, 1)]
    X = [[r[0] - mean[0], r[1] - mean[1]] for r in P]
    C = [[sum(r[i] * r[j] for r in X) / n for j in (0, 1)] for i in (0, 1)]
    return {"mean": [float(v) for v in mean], "C": [[float(v) for v in row] for row in C]}
