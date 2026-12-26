"""Brings c / r to the other side without turning its sign round."""

import math


def answer(p):
    c, r, n = p["c"], p["r"], p["n"]
    t = n + c / r
    return {"t": t, "V": (c + r * t) * math.exp(-t / n), "c0": r * n}
