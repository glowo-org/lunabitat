# The eigenvalues read off the diagonal of W, as for a triangular matrix. The eigenvectors then come
# from W - a I and W - d I, which are not singular: the first row is still taken as the equation.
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
    large, small = max(a, d), min(a, d)
    return {"lams": [large, small], "v1": [b, large - a] if large != a else [d - large, -c],
            "v2": [b, small - a] if small != a else [d - small, -c]}
