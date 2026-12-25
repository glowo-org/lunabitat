# det(W - lambda I) written as lambda^2 + (trace) lambda + det: the sign of the trace is lost, and
# both eigenvalues come out with the wrong sign. The eigenvectors are right.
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
    return {"lams": [-l1, -l2], "v1": [b, l1 - a], "v2": [b, l2 - a]}
