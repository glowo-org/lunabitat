# From the row (a - lambda) x + b y = 0 the right two numbers, b and lambda - a, but in the wrong order:
# (lambda - a, b) for (b, lambda - a).
import math


def answer(p):
    (a, b), (c, d) = p["A"]
    trace, det = a + d, a * d - b * c
    root = math.isqrt(trace * trace - 4 * det)
    small, large = (trace - root) // 2, (trace + root) // 2
    return {"v_small": [small - a, b], "v_large": [large - a, b]}
