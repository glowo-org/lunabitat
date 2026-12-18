# M M^T for M^T M: the dot products of the rows of M, not of its columns. For a true rotation both
# are the identity; for a drifted one they differ. (R is right.)
from fractions import Fraction


def cross(b, c):
    return [b[1] * c[2] - b[2] * c[1], b[2] * c[0] - b[0] * c[2], b[0] * c[1] - b[1] * c[0]]


def gram(p):
    """M^T M: every column of M dotted with every column. M is in tenths, so the work is exact."""
    M = [[Fraction(round(v * 10), 10) for v in row] for row in p["frame"]["M"]]
    return [[float(sum(M[k][i] * M[k][j] for k in range(2))) for j in range(2)] for i in range(2)]


def columns(p):
    """The first two columns of the rotation, as fractions: the missing entry of the second one is
    the number that makes its dot product with the first column zero."""
    f = p["frame"]
    r1 = [Fraction(v, f["den"]) for v in f["r1"]]
    r2 = [Fraction(v, f["den"]) if k != f["hole"] else None for k, v in enumerate(f["r2"])]
    known = sum(r1[k] * r2[k] for k in range(3) if k != f["hole"])
    r2[f["hole"]] = -known / r1[f["hole"]]
    return r1, r2


def matrix(r1, r2, r3):
    """The three columns side by side, as rows of floats."""
    return [[float(c[k]) for c in (r1, r2, r3)] for k in range(3)]


def answer(p):
    M = [[Fraction(round(v * 10), 10) for v in row] for row in p["frame"]["M"]]
    G = [[float(sum(M[i][k] * M[j][k] for k in range(2))) for j in range(2)] for i in range(2)]
    r1, r2 = columns(p)
    return {"G": G, "R": matrix(r1, r2, cross(r1, r2))}
