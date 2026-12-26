"""The pot loses 1/n of its worth per second and gains r coins: both are equal when it holds r n coins."""

import math


def answer(p):
    c, r, n = p["c"], p["r"], p["n"]
    t = n - c / r
    return {"t": t, "V": (c + r * t) * math.exp(-t / n), "c0": r * n}
