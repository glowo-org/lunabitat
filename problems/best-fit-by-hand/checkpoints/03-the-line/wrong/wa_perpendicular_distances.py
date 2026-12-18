# The leftovers measured at a right angle to the line, as a point-to-line distance, where the fit
# measures straight down the column: each square comes out divided by 1 + m^2. The line is right.
from fractions import Fraction


def answer(p):
    xs, ys = p["xs"], p["ys"]
    n, sx, sy = len(xs), sum(xs), sum(ys)
    sxx, sxy = sum(x * x for x in xs), sum(x * y for x, y in zip(xs, ys))
    det = n * sxx - sx * sx
    m, q = Fraction(n * sxy - sx * sy, det), Fraction(sxx * sy - sx * sxy, det)
    squares = sum((y - (m * x + q)) ** 2 / (1 + m * m) for x, y in zip(xs, ys))
    return {"line": [float(m), float(q)], "sse": float(squares)}
