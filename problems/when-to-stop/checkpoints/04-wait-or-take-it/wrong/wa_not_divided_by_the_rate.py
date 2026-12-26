"""Ends the algebra too early: r t = r n - c, and that is typed for t."""

import math


def answer(p):
    c, r, n = p["c"], p["r"], p["n"]
    t = r * n - c
    return {"t": t, "V": (c + r * t) * math.exp(-t / n), "c0": r * n}
