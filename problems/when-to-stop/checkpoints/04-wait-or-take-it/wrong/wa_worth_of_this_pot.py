"""Takes the pot at once when it holds what waiting is worth in the first pot. But with more coins at the start, waiting is worth more too."""

import math


def answer(p):
    c, r, n = p["c"], p["r"], p["n"]
    t = n - c / r
    worth = (c + r * t) * math.exp(-t / n)
    return {"t": t, "V": worth, "c0": worth}
