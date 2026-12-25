import math


def answer(p):
    """The slip of *Bowl, Trough or Saddle* carried over: the long half-axis looked for along the
    eigenvector of the small eigenvalue of A^T A. The two pairs change places."""
    A = p["A"]
    (a, b), (c, d) = A
    g11, g12, g22 = a * a + c * c, a * b + c * d, b * b + d * d
    l1 = (g11 + g22) / 2 + math.hypot((g11 - g22) / 2, g12)
    n = math.hypot(g12, l1 - g11)
    v1 = [g12 / n, (l1 - g11) / n]
    v2 = [-v1[1], v1[0]]
    times = lambda v: [a * v[0] + b * v[1], c * v[0] + d * v[1]]
    return {"v1": v2, "v2": v1, "a1": times(v2), "a2": times(v1)}
