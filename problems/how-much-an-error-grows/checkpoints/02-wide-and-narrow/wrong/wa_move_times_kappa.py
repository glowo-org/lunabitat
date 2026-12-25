# The condition number used as the factor on the error itself: move = kappa times the error of the
# reading. kappa bounds the growth of a relative error, in the worst case; it is not the distance
# that this error moves the point.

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



def answer(p):
    wide, narrow = _pair(p, 2), _pair(p, 3)
    eps = Fraction(str(p["eps"]))
    return {"k_wide": _kappa(wide), "k_narrow": _kappa(narrow), "move": float(eps) * _kappa(narrow)}
