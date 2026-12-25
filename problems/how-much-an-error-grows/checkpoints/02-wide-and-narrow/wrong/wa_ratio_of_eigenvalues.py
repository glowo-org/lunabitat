# The eigenvalues of each matrix itself in the place of its singular values: the larger size over
# the smaller, 1 when they are not real.

import math
from fractions import Fraction


def _pair(p, other):
    """The matrix of camera 1 and camera `other` (2 or 3), one camera per row, in fractions."""
    return [[Fraction(r[0], r[2]), Fraction(r[1], r[2])] for r in (p["R"][0], p["R"][other - 1])]


def _det(A):
    return A[0][0] * A[1][1] - A[0][1] * A[1][0]


def _sigmas(A):
    """The singular values of A, the larger first: the square roots of the eigenvalues of A^T A."""
    g11 = A[0][0] ** 2 + A[1][0] ** 2
    g12 = A[0][0] * A[0][1] + A[1][0] * A[1][1]
    g22 = A[0][1] ** 2 + A[1][1] ** 2
    trace, det = float(g11 + g22), float(g11 * g22 - g12 * g12)
    root = math.sqrt(max(0.0, trace * trace - 4 * det))
    return math.sqrt((trace + root) / 2), math.sqrt((trace - root) / 2)


def _kappa(A):
    s1, s2 = _sigmas(A)
    return s1 / s2


def _move(A, eps):
    """How far the point moves when the second camera of A reads eps too much: |A^-1 (0, eps)|."""
    det = _det(A)
    dX = [-A[0][1] / det * eps, A[0][0] / det * eps]
    return math.sqrt(float(dX[0]) ** 2 + float(dX[1]) ** 2)



def _eigen_ratio(A):
    trace, det = float(A[0][0] + A[1][1]), float(_det(A))
    disc = trace * trace - 4 * det
    if disc < 0:
        return 1.0
    sizes = sorted((abs((trace + math.sqrt(disc)) / 2), abs((trace - math.sqrt(disc)) / 2)))
    return sizes[1] / sizes[0]


def answer(p):
    wide, narrow = _pair(p, 2), _pair(p, 3)
    eps = Fraction(str(p["eps"]))
    return {"k_wide": _eigen_ratio(wide), "k_narrow": _eigen_ratio(narrow), "move": _move(narrow, eps)}
