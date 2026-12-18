# The right numbers in the wrong boxes: (q, m) typed for (m, q). The sum of squares is right.
from fractions import Fraction


def answer(p):
    xs, ys = p["xs"], p["ys"]
    n, sx, sy = len(xs), sum(xs), sum(ys)
    sxx, sxy = sum(x * x for x in xs), sum(x * y for x, y in zip(xs, ys))
    det = n * sxx - sx * sx
    m, q = Fraction(n * sxy - sx * sy, det), Fraction(sxx * sy - sx * sxy, det)
    left = [y - (m * x + q) for x, y in zip(xs, ys)]
    return {"line": [float(q), float(m)], "sse": float(sum(e * e for e in left))}
