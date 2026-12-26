"""The moment is right, but the worth counts only the coins that have fallen in, not those from the start."""

import math


def answer(p):
    c, r, n = p["c"], p["r"], p["n"]
    t = n - c / r
    return {"t": t, "V": r * t * math.exp(-t / n), "c0": r * n}
