"""The chain rule without its inner slope: 1 / (2 r) for the slope of the root, in place of 2 t / (2 r)."""

import math


def answer(p):
    s, t0, t1, m = p["s"], p["t0"], p["t1"], p["m"]
    c = p["c"][0] / p["c"][1]
    step = t0 - t1
    r0, r1 = math.hypot(t0, s), math.hypot(t1, s)
    line = m + c * r0 - c / (2 * r0) * step
    return {"line": line, "miss": m + c * r1 - line}
