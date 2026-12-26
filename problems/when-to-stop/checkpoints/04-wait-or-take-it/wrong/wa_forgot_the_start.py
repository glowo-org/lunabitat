"""Leaves out the coins that are in the pot at the start: the best moment of an empty pot is n."""

import math


def answer(p):
    c, r, n = p["c"], p["r"], p["n"]
    t = n
    return {"t": t, "V": (c + r * t) * math.exp(-t / n), "c0": r * n}
