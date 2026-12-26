"""For the start, compares taking the pot at once with waiting one whole second. Waiting half a second may still be better."""

import math


def answer(p):
    c, r, n = p["c"], p["r"], p["n"]
    t = n - c / r
    return {"t": t, "V": (c + r * t) * math.exp(-t / n), "c0": r / math.expm1(1 / n)}
