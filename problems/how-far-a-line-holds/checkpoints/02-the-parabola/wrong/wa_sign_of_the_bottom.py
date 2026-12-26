"""Adds the two parts of the quotient rule instead of subtracting: x'' = c (1 / r + t^2 / r^3)."""

import math


def answer(p):
    s, t0, t1, m = p["s"], p["t0"], p["t1"], p["m"]
    c = p["c"][0] / p["c"][1]
    step = t0 - t1
    r0, r1 = math.hypot(t0, s), math.hypot(t1, s)
    miss = c * r1 - c * r0 + c * t0 / r0 * step
    adds = c * (1 / r0 + t0**2 / r0**3) / 2 * step**2
    return {"adds": adds, "miss2": miss - adds}
