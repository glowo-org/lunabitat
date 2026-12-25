import math


def answer(p):
    """The slip: the lengths of the two columns, the stretches of e_1 and e_2, taken for the largest
    and the smallest stretch."""
    (a, b), (c, d) = p["A"]
    G = [[a * a + c * c, a * b + c * d], [a * b + c * d, b * b + d * d]]
    return {"G": G, "sigmas": sorted((math.hypot(a, c), math.hypot(b, d)), reverse=True)}
