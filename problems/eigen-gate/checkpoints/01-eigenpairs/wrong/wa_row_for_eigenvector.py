# A row of W - lambda I given as the eigenvector. The row is the equation; the eigenvector is the
# vector that the row sends to zero, at a right angle to it.
import math


def eigenvalues(W):
    """The two eigenvalues of a 2x2 matrix with whole eigenvalues, larger first: the roots of
    lambda^2 - (trace) lambda + det."""
    (a, b), (c, d) = W
    trace, det = a + d, a * d - b * c
    root = math.isqrt(trace * trace - 4 * det)
    return (trace + root) // 2, (trace - root) // 2


def answer(p):
    (a, b), (c, d) = p["W"]
    l1, l2 = eigenvalues(p["W"])
    return {"lams": [l1, l2], "v1": [a - l1, b], "v2": [a - l2, b]}
