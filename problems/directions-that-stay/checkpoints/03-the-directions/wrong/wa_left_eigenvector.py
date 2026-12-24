# The columns of A - lambda I taken for its rows: the vector found is sent to zero by the transpose,
# so it is an eigenvector of A^T (a "left" eigenvector of A), not of A.
import math


def answer(p):
    (a, b), (c, d) = p["A"]
    trace, det = a + d, a * d - b * c
    root = math.isqrt(trace * trace - 4 * det)
    small, large = (trace - root) // 2, (trace + root) // 2
    # the first column of A - lambda I is (a - lambda, c): read as an equation, (c, lambda - a) solves it
    return {"v_small": [c, small - a], "v_large": [c, large - a]}
