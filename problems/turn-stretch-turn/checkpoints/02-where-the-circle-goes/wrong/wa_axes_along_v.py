import math


def answer(p):
    """The slip: the half-axes laid along the input directions, sigma_1 v_1 and sigma_2 v_2, as a
    symmetric matrix would have them. The turn that comes with the stretch is forgotten."""
    (a, b), (c, d) = p["A"]
    g11, g12, g22 = a * a + c * c, a * b + c * d, b * b + d * d
    mean, gap = (g11 + g22) / 2, math.hypot((g11 - g22) / 2, g12)
    n = math.hypot(g12, mean + gap - g11)
    v1 = [g12 / n, (mean + gap - g11) / n]
    v2 = [-v1[1], v1[0]]
    s1, s2 = math.sqrt(mean + gap), math.sqrt(mean - gap)
    return {"v1": v1, "v2": v2, "a1": [s1 * v1[0], s1 * v1[1]], "a2": [s2 * v2[0], s2 * v2[1]]}
