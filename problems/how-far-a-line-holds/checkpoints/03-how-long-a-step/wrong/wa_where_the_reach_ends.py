"""Types the noise level at which the reach ends, not how long the step is."""

import math


def answer(p):
    s, t0, t1, m = p["s"], p["t0"], p["t1"], p["m"]
    c = p["c"][0] / p["c"][1]
    r0, r1 = math.hypot(t0, s), math.hypot(t1, s)
    limit = p["limit"][0] / p["limit"][1]
    reach = lambda r: math.sqrt(2 * limit * r**3 / (abs(c) * s**2))
    return {"early": t0 - reach(r0), "late": t1 - reach(r1)}
