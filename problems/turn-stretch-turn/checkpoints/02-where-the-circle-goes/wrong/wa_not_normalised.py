import math


def answer(p):
    """The slip: the eigenvectors of A^T A as the null space gives them, in whole numbers, not divided
    by their length; their images are too long by the same factor."""
    A = p["A"]
    (a, b), (c, d) = A
    g11, g12, g22 = a * a + c * c, a * b + c * d, b * b + d * d
    l1 = (g11 + g22) / 2 + math.hypot((g11 - g22) / 2, g12)
    x, y = round(g12), round(l1 - g11)
    g = math.gcd(x, y)
    v1 = [x // g, y // g]
    v2 = [-v1[1], v1[0]]
    times = lambda v: [a * v[0] + b * v[1], c * v[0] + d * v[1]]
    return {"v1": v1, "v2": v2, "a1": times(v1), "a2": times(v2)}
