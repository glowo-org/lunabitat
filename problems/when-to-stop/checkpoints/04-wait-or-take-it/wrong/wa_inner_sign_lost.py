"""Loses the minus sign of the inner slope, so both terms of the product rule are positive."""

import math


def answer(p):
    c, r, n = p["c"], p["r"], p["n"]
    t = -n - c / r
    return {"t": t, "V": (c + r * t) * math.exp(-t / n), "c0": r * n}
