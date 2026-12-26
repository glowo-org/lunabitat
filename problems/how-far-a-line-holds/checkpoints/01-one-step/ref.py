"""The slope at t0 is c t0 / r0. The noise falls, so the step in t is negative."""

import math


def answer(p):
    s, t0, t1, m = p["s"], p["t0"], p["t1"], p["m"]
    c = p["c"][0] / p["c"][1]
    step = t0 - t1
    r0, r1 = math.hypot(t0, s), math.hypot(t1, s)
    line = m + c * r0 - c * t0 / r0 * step
    return {"line": line, "miss": m + c * r1 - line}
