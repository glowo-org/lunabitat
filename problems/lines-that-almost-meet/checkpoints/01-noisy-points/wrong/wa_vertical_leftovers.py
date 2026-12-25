# The line of "The Line Nobody Is On": y = m x + k by the normal equations, leftovers along the
# columns. Written as m x - y + k = 0 and scaled to a^2 + b^2 = 1, with the sum of its squared
# leftovers along the columns, and the same sum for the flat line through the centroid as the largest.
import math


def answer(p):
    xs, ys = [q[0] for q in p["pts"]], [q[1] for q in p["pts"]]
    n = len(xs)
    sx, sy = sum(xs), sum(ys)
    sxx, sxy = sum(x * x for x in xs), sum(x * y for x, y in zip(xs, ys))
    m = (n * sxy - sx * sy) / (n * sxx - sx * sx)
    k = (sy - m * sx) / n
    scale = math.hypot(m, 1)
    sums = [sum((y - m * x - k) ** 2 for x, y in zip(xs, ys)), sum((y - sy / n) ** 2 for y in ys)]
    return {"line": [m / scale, -1 / scale, k / scale], "sums": sums}
