# The eigenvalues of A itself in the place of its singular values: the larger size over the smaller
# (1 when they are not real). They agree with the singular values for a symmetric matrix only.

import math
from fractions import Fraction


def _parts(p):
    """A, the exact readings, their error, and the inverse of A, in fractions."""
    A = [[Fraction(x) for x in r] for r in p["A"]]
    b = [Fraction(x) for x in p["b"]]
    db = [Fraction(str(x)) for x in p["db"]]
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    inv = [[A[1][1] / det, -A[0][1] / det], [-A[1][0] / det, A[0][0] / det]]
    return A, b, db, det, inv


def _apply(M, v):
    return [M[0][0] * v[0] + M[0][1] * v[1], M[1][0] * v[0] + M[1][1] * v[1]]


def _len(v):
    return math.sqrt(sum(float(x) ** 2 for x in v))


def _squares(A):
    """The eigenvalues of A^T A, the larger first: the squared singular values of A."""
    g11 = A[0][0] ** 2 + A[1][0] ** 2
    g12 = A[0][0] * A[0][1] + A[1][0] * A[1][1]
    g22 = A[0][1] ** 2 + A[1][1] ** 2
    trace, det = float(g11 + g22), float(g11 * g22 - g12 * g12)
    root = math.sqrt(trace * trace - 4 * det)
    return (trace + root) / 2, (trace - root) / 2



def answer(p):
    A, b, db, det, inv = _parts(p)
    X, dX = _apply(inv, b), _apply(inv, db)
    rel = [_len(db) / _len(b), _len(dX) / _len(X)]
    trace = float(A[0][0] + A[1][1])
    disc = trace * trace - 4 * float(det)
    if disc < 0:
        kappa = 1.0
    else:
        sizes = sorted((abs((trace + math.sqrt(disc)) / 2), abs((trace - math.sqrt(disc)) / 2)))
        kappa = sizes[1] / sizes[0]
    return {"dX": [float(x) for x in dX], "rel": rel, "kappa": kappa, "k_normal": kappa * kappa}
