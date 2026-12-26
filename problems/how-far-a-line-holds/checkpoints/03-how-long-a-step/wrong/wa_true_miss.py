"""Finds the step at which the tangent itself misses the curve by the limit, by trying steps; the question is about the parabola's part."""

import math


def answer(p):
    s, t0, t1, m = p["s"], p["t0"], p["t1"], p["m"]
    c = p["c"][0] / p["c"][1]
    step = t0 - t1
    r0, r1 = math.hypot(t0, s), math.hypot(t1, s)
    limit = p["limit"][0] / p["limit"][1]


    def reach(t, r):
        low, high = 0.0, float(t)
        for _ in range(60):
            h = (low + high) / 2
            miss = abs(c) * (math.hypot(t - h, s) - r + t / r * h)
            low, high = (h, high) if miss < limit else (low, h)
        return low


    return {"early": reach(t0, r0), "late": reach(t1, r1)}
