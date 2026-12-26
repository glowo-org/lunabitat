"""The moment is right, but the worth is only what the pot holds then."""

import math


def answer(p):
    c, r, n = p["c"], p["r"], p["n"]
    t = n - c / r
    return {"t": t, "V": c + r * t, "c0": r * n}
