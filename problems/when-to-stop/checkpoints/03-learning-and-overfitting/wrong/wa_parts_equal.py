"""Looks for the moment where the two parts are equal, not where their slopes cancel: a e^(-t / tau) = b t."""

import math


def answer(p):
    a, tau, b = p["a"], p["tau"], p["b"]
    lo, hi = 0.0, 100.0
    for _ in range(100):  # the falling part is above the climbing one up to the moment looked for
        t = (lo + hi) / 2
        lo, hi = (t, hi) if a * math.exp(-t / tau) > b * t else (lo, t)
    return {"t": t, "L": a * math.exp(-t / tau) + b * t}
