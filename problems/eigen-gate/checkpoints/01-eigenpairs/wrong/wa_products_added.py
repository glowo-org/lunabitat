# The determinant taken as ad + bc: the two products added. The polynomial lambda^2 - (trace) lambda
# + (ad + bc) has other roots, or none; then the place where it is nearest to 0 is given twice.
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
    trace, det = a + d, a * d + b * c
    root = math.sqrt(max(trace * trace - 4 * det, 0))
    l1, l2 = eigenvalues(p["W"])
    return {"lams": [(trace + root) / 2, (trace - root) / 2], "v1": [b, l1 - a], "v2": [b, l2 - a]}
