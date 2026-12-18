# The slope as the mean of the three slopes between neighbouring points, then the intercept that
# puts the line through the centroid. A short step between two columns counts as much as a long one.
from fractions import Fraction


def answer(p):
    xs, ys = p["xs"], p["ys"]
    m = sum(Fraction(ys[i + 1] - ys[i], xs[i + 1] - xs[i]) for i in range(len(xs) - 1)) / (len(xs) - 1)
    q = Fraction(sum(ys), len(ys)) - m * Fraction(sum(xs), len(xs))
    left = [y - (m * x + q) for x, y in zip(xs, ys)]
    return {"line": [float(m), float(q)], "sse": float(sum(e * e for e in left))}
