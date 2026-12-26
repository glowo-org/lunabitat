"""Takes the noise level t1 itself as the step, not the change from t0 to t1."""

import math


def answer(p):
    s, t0, t1, m = p["s"], p["t0"], p["t1"], p["m"]
    c = p["c"][0] / p["c"][1]
    r0, r1 = math.hypot(t0, s), math.hypot(t1, s)
    line = m + c * r0 + c * t0 / r0 * t1
    return {"line": line, "miss": m + c * r1 - line}
