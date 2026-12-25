# The eigenvalues of W, from checkpoint 1, used for the second warp U: W^n x0. The lines are the same,
# the factors are not. The coordinates are right.
import math
from fractions import Fraction


def apply(A, v):
    return [sum(a * x for a, x in zip(row, v)) for row in A]


def primitive(v):
    """A whole vector without a common factor, its first nonzero entry positive: how the page writes
    an eigenvector."""
    g = math.gcd(*v)
    w = [x // g for x in v]
    lead = next(x for x in w if x)
    return [-x for x in w] if lead < 0 else w


def eigen(W):
    """l1 > l2, the eigenvalues of W, and the eigenvectors v1, v2 of the page."""
    (a, b), (c, d) = W
    trace, det = a + d, a * d - b * c
    root = math.isqrt(trace * trace - 4 * det)
    l1, l2 = (trace + root) // 2, (trace - root) // 2
    return l1, l2, primitive([b, l1 - a]), primitive([b, l2 - a])


def coordinates(v1, v2, x):
    """c = V^-1 x for V = [v1 v2]."""
    det = Fraction(v1[0] * v2[1] - v2[0] * v1[1])
    return [(v2[1] * x[0] - v2[0] * x[1]) / det, (-v1[1] * x[0] + v1[0] * x[1]) / det]


def floats(v):
    return [float(x) for x in v]


def answer(p):
    x0, n = p["x0"], p["n"]
    l1, l2, v1, v2 = eigen(p["W"])
    c1, c2 = coordinates(v1, v2, x0)
    xn = [c1 * l1 ** n * v1[k] + c2 * l2 ** n * v2[k] for k in (0, 1)]
    return {"c": floats([c1, c2]), "xn": floats(xn)}
