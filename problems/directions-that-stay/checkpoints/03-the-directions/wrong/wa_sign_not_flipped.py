# From the row (a - lambda) x + b y = 0 the vector (b, a - lambda): the term is taken to the other
# side of the equals sign without changing its sign.
import math


def answer(p):
    (a, b), (c, d) = p["A"]
    trace, det = a + d, a * d - b * c
    root = math.isqrt(trace * trace - 4 * det)
    small, large = (trace - root) // 2, (trace + root) // 2
    return {"v_small": [b, a - small], "v_large": [b, a - large]}
