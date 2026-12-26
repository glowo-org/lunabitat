"""Types the grey value where the parabola lands, not what it adds."""

import math


def answer(p):
    s, t0, t1, m = p["s"], p["t0"], p["t1"], p["m"]
    c = p["c"][0] / p["c"][1]
    step = t0 - t1
    r0, r1 = math.hypot(t0, s), math.hypot(t1, s)
    miss = c * r1 - c * r0 + c * t0 / r0 * step
    adds = m + c * r0 - c * t0 / r0 * step + c * s**2 / r0**3 / 2 * step**2
    return {"adds": adds, "miss2": m + c * r1 - adds}
