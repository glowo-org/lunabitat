# From the row (a - lambda) x + b y = 0 the vector (b, a - lambda): the term is taken to the other
# side of the equals sign without changing its sign.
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
    return {"lams": [l1, l2], "v1": [b, a - l1], "v2": [b, a - l2]}
