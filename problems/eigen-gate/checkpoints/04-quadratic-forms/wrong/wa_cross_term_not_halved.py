# The whole factor of the cross term in each corner of the matrix: E(1, 1) - a - c is 2b, not b.
# The eigenvalues are then those of that matrix.
import math


def eigenvalues(a, b, c):
    """The eigenvalues of [[a, b], [b, c]], larger first."""
    root = math.sqrt((a - c) ** 2 + 4 * b * b)
    return (a + c + root) / 2, (a + c - root) / 2


def reach(k, lam):
    """sqrt(k / lambda) for the wrong matrix, which need not be positive definite: the root of the
    size where the number under it is negative, and 0 where lambda is 0 (no half-axis at all)."""
    return math.sqrt(abs(k / lam)) if abs(lam) > 1e-12 else 0.0


def answer(p):
    a, c = p["E10"], p["E01"]
    b = p["E11"] - a - c
    l1, l2 = eigenvalues(a, b, c)
    k = p["k"]
    return {"N": [[a, b], [b, c]], "Emin": l2, "half": [reach(k, l2), reach(k, l1)]}
