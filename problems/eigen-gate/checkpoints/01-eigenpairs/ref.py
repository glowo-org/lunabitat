import math


def eigenvalues(W):
    """The two eigenvalues of a 2x2 matrix with whole eigenvalues, larger first: the roots of
    lambda^2 - (trace) lambda + det."""
    (a, b), (c, d) = W
    trace, det = a + d, a * d - b * c
    root = math.isqrt(trace * trace - 4 * det)
    return (trace + root) // 2, (trace - root) // 2


def null_vector(B):
    """A vector that a singular 2x2 matrix sends to zero: its first row (m, n) that is not zero is the
    one equation m x + n y = 0, and (n, -m) solves it."""
    row = B[0] if any(B[0]) else B[1]
    return [row[1], -row[0]]


def answer(p):
    """The roots of det(W - lambda I), and for each the null space of W - lambda I."""
    W = p["W"]
    (a, b), (c, d) = W
    l1, l2 = eigenvalues(W)
    return {"lams": [l1, l2],
            "v1": null_vector([[a - l1, b], [c, d - l1]]),
            "v2": null_vector([[a - l2, b], [c, d - l2]])}
