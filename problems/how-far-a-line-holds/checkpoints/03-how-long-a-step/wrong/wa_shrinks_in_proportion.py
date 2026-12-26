"""Shortens the step of checkpoint 2 as many times as its parabola's part is too large; but the part shrinks with the square."""

import math


def answer(p):
    s, t0, t1, m = p["s"], p["t0"], p["t1"], p["m"]
    c = p["c"][0] / p["c"][1]
    step = t0 - t1
    r0, r1 = math.hypot(t0, s), math.hypot(t1, s)
    limit = p["limit"][0] / p["limit"][1]
    adds = abs(c) * s**2 / r0**3 / 2 * step**2
    reach = lambda t, r: step * limit / adds
    return {"early": reach(t0, r0), "late": reach(t1, r1)}
