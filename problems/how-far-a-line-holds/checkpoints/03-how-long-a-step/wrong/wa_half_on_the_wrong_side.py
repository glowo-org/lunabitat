"""Solves (1/2) |x''| h^2 = limit as h^2 = limit / (2 |x''|)."""

import math


def answer(p):
    s, t0, t1, m = p["s"], p["t0"], p["t1"], p["m"]
    c = p["c"][0] / p["c"][1]
    step = t0 - t1
    r0, r1 = math.hypot(t0, s), math.hypot(t1, s)
    limit = p["limit"][0] / p["limit"][1]
    reach = lambda t, r: math.sqrt(limit * r**3 / (2 * abs(c) * s**2))
    return {"early": reach(t0, r0), "late": reach(t1, r1)}
