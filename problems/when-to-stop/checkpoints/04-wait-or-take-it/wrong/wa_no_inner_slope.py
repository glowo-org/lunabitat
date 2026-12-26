"""Takes -e^(-t / n) for the slope of e^(-t / n), without the factor 1 / n."""

import math


def answer(p):
    c, r, n = p["c"], p["r"], p["n"]
    t = 1 - c / r
    return {"t": t, "V": (c + r * t) * math.exp(-t / n), "c0": r}
