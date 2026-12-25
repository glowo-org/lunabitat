# A row of A - lambda I given as the eigenvector. The row is the equation; the eigenvector is the
# vector that the row sends to zero, at a right angle to it.
import math


def answer(p):
    (a, b), (c, d) = p["A"]
    trace, det = a + d, a * d - b * c
    root = math.isqrt(trace * trace - 4 * det)
    small, large = (trace - root) // 2, (trace + root) // 2
    return {"v_small": [a - small, b], "v_large": [a - large, b]}
