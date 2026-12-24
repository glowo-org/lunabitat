# The sign of the middle term lost: lambda^2 + (a + d) lambda + (ad - bc). Its roots are the right
# eigenvalues with their signs changed.
import math


def answer(p):
    (a, b), (c, d) = p["A"]
    trace, det = a + d, a * d - b * c
    root = math.sqrt(trace * trace - 4 * det)
    return {"poly": [trace, det], "lams": [(-trace - root) / 2, (-trace + root) / 2]}
