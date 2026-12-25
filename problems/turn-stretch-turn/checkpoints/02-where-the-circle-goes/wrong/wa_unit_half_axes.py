import math


def answer(p):
    """The slip: the half-axes given as unit vectors, the directions u_1 and u_2 without their lengths
    sigma_1 and sigma_2."""
    A = p["A"]
    (a, b), (c, d) = A
    g11, g12, g22 = a * a + c * c, a * b + c * d, b * b + d * d
    l1 = (g11 + g22) / 2 + math.hypot((g11 - g22) / 2, g12)
    n = math.hypot(g12, l1 - g11)
    v1 = [g12 / n, (l1 - g11) / n]
    v2 = [-v1[1], v1[0]]
    times = lambda v: [a * v[0] + b * v[1], c * v[0] + d * v[1]]
    unit = lambda v: [v[0] / math.hypot(*v), v[1] / math.hypot(*v)]
    return {"v1": v1, "v2": v2, "a1": unit(times(v1)), "a2": unit(times(v2))}
