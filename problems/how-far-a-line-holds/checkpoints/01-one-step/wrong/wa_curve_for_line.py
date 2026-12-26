"""Types where the curve is at t1, not where the step lands; and for the miss, how far the curve has come."""

import math


def answer(p):
    s, t0, t1, m = p["s"], p["t0"], p["t1"], p["m"]
    c = p["c"][0] / p["c"][1]
    step = t0 - t1
    r0, r1 = math.hypot(t0, s), math.hypot(t1, s)
    line = m + c * r1
    return {"line": line, "miss": c * (r1 - r0)}
