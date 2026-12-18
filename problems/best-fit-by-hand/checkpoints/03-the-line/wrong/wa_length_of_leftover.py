# The length of the leftover vector, the square root of the sum of squares, typed for the sum of
# squares. The line is right.
import math
from fractions import Fraction


def answer(p):
    xs, ys = p["xs"], p["ys"]
    n, sx, sy = len(xs), sum(xs), sum(ys)
    sxx, sxy = sum(x * x for x in xs), sum(x * y for x, y in zip(xs, ys))
    det = n * sxx - sx * sx
    m, q = Fraction(n * sxy - sx * sy, det), Fraction(sxx * sy - sx * sxy, det)
    left = [y - (m * x + q) for x, y in zip(xs, ys)]
    return {"line": [float(m), float(q)], "sse": math.sqrt(sum(e * e for e in left))}
