# The line through the first and the last point, the two in the middle not used. Its sum of
# squared leftovers is larger than the least one.
from fractions import Fraction


def answer(p):
    xs, ys = p["xs"], p["ys"]
    m = Fraction(ys[-1] - ys[0], xs[-1] - xs[0])
    q = ys[0] - m * xs[0]
    left = [y - (m * x + q) for x, y in zip(xs, ys)]
    return {"line": [float(m), float(q)], "sse": float(sum(e * e for e in left))}
