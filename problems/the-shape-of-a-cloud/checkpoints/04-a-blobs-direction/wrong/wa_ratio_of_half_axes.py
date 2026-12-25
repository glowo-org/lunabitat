# The ratio of the two half-axes is given, the root of the ratio of the variances.
import math


def moments(points):
    """a, b, c of X^T X for the centred points, and its eigenvalues, larger first."""
    n = len(points)
    mx, my = sum(x for x, _ in points) / n, sum(y for _, y in points) / n
    a = sum((x - mx) ** 2 for x, _ in points)
    b = sum((x - mx) * (y - my) for x, y in points)
    c = sum((y - my) ** 2 for _, y in points)
    root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
    return a, b, c, (a + c + root) / 2, (a + c - root) / 2


def answer(p):
    points = [(x, y) for y, row in enumerate(p["mask"]) for x, v in enumerate(row) if v]
    a, b, c, lam1, lam2 = moments(points)
    return {"dir": [b, lam1 - a], "ratio": math.sqrt(lam1 / lam2)}
