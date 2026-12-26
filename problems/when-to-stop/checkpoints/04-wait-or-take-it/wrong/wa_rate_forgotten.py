"""Counts as if one coin fell in per second, in the moment and in the start."""

import math


def answer(p):
    c, r, n = p["c"], p["r"], p["n"]
    t = n - c
    return {"t": t, "V": (c + r * t) * math.exp(-t / n), "c0": n}
