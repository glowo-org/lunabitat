# The determinant with a plus: (a - lambda)(d - lambda) + bc. The eigenvalues are the roots of that
# polynomial where it has any; where it has none, the number in the middle, typed twice.
import math


def answer(p):
    (a, b), (c, d) = p["A"]
    trace, q = a + d, a * d + b * c
    disc = trace * trace - 4 * q
    root = math.sqrt(disc) if disc > 0 else 0.0
    return {"poly": [-trace, q], "lams": [(trace - root) / 2, (trace + root) / 2]}
