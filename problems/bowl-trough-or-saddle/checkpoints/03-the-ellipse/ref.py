import math


def answer(p):
    """In the eigen-axes the curve is lam1 s^2 + lam2 t^2 = k. On the axis of q2 (s = 0) it is
    reached at t = sqrt(k / lam2), on the axis of q1 at s = sqrt(k / lam1): the smaller eigenvalue
    has the longer half-axis. Its end is that length times the unit eigenvector q2."""
    (a, b), (_, c) = p["M"]
    k = p["k"]
    root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
    lam1, lam2 = (a + c + root) / 2, (a + c - root) / 2
    x, y = b, lam2 - a                      # the first row of (M - lam2 I) v = 0
    size = math.hypot(x, y)
    long, short = math.sqrt(k / lam2), math.sqrt(k / lam1)
    return {"half": [long, short], "far": [long * x / size, long * y / size]}
