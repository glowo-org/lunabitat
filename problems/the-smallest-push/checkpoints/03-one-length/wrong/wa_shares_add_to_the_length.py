"""Shares the length so that the two changes add up to L."""

import math


def answer(p):
    a, b, (k, q, r, _) = p["a"], p["b"], p["k"]
    ga, gb = 2 * k * a + q * b, q * a + 2 * r * b
    way = -1 if p["z0"] > 0 else 1
    L, size = p["L"], math.hypot(ga, gb)
    return {"push": [way * L * ga / (abs(ga) + abs(gb)), way * L * gb / (abs(ga) + abs(gb))]}
