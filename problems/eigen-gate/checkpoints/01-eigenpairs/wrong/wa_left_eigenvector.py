# The columns of W - lambda I taken for its rows: the vector found is sent to zero by the transpose,
# so it is an eigenvector of W^T, not of W.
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
    # the first column of W - lambda I is (a - lambda, c): read as an equation, (c, lambda - a) solves it
    return {"lams": [l1, l2], "v1": [c, l1 - a], "v2": [c, l2 - a]}
