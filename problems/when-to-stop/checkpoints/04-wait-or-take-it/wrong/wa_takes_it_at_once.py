"""Sees that every coin loses worth from the first second on, and takes the pot at the start."""

import math


def answer(p):
    c, r, n = p["c"], p["r"], p["n"]
    return {"t": 0, "V": c, "c0": r * n}
