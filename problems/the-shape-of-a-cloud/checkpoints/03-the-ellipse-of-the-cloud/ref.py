import math


def answer(p):
    """The variance along a unit d is the form d^T C d, which runs from the smaller eigenvalue of C to
    the larger; the larger is taken along its eigenvector. The half-axes of the ellipse are the two
    standard deviations, the roots of the eigenvalues."""
    (a, b), (_, c) = p["C"]
    root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
    lam1, lam2 = (a + c + root) / 2, (a + c - root) / 2
    axis = [b, lam1 - a]                      # the first row of (C - lam1 I) v = 0
    return {"lams": [lam1, lam2], "axis": axis, "half": [math.sqrt(lam1), math.sqrt(lam2)]}
