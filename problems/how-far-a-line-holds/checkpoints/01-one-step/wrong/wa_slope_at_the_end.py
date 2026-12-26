"""Uses the slope at t1, where the step ends; the sampler knows only the one at t0."""

import math


def answer(p):
    s, t0, t1, m = p["s"], p["t0"], p["t1"], p["m"]
    c = p["c"][0] / p["c"][1]
    step = t0 - t1
    r0, r1 = math.hypot(t0, s), math.hypot(t1, s)
    line = m + c * r0 - c * t1 / r1 * step
    return {"line": line, "miss": m + c * r1 - line}
