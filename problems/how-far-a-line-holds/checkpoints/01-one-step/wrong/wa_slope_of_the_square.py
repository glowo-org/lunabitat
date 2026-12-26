"""Takes t, not 2 t, for the slope of t^2 inside the root, so the slope is half as large."""

import math


def answer(p):
    s, t0, t1, m = p["s"], p["t0"], p["t1"], p["m"]
    c = p["c"][0] / p["c"][1]
    step = t0 - t1
    r0, r1 = math.hypot(t0, s), math.hypot(t1, s)
    line = m + c * r0 - c * t0 / (2 * r0) * step
    return {"line": line, "miss": m + c * r1 - line}
