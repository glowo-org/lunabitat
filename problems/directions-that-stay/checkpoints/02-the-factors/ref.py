import math


def answer(p):
    """det(A - lambda I) = (a - lambda)(d - lambda) - bc = lambda^2 - (a + d) lambda + (ad - bc); the
    eigenvalues are its two roots."""
    (a, b), (c, d) = p["A"]
    trace, det = a + d, a * d - b * c
    root = math.sqrt(trace * trace - 4 * det)
    return {"poly": [-trace, det], "lams": [(trace - root) / 2, (trace + root) / 2]}
