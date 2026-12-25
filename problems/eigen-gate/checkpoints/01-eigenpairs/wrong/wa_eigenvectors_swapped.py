# Both eigenvectors are right, but each is typed into the field of the other eigenvalue: v_1 belongs
# to the larger eigenvalue.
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
    return {"lams": [l1, l2], "v1": [b, l2 - a], "v2": [b, l1 - a]}
