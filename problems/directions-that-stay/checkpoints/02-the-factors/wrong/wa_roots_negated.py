# The polynomial is right, but its roots are read off with the wrong signs: from the factors
# (lambda - r1)(lambda - r2) the numbers -r1 and -r2.
import math


def answer(p):
    (a, b), (c, d) = p["A"]
    trace, det = a + d, a * d - b * c
    root = math.sqrt(trace * trace - 4 * det)
    return {"poly": [-trace, det], "lams": [-(trace - root) / 2, -(trace + root) / 2]}
