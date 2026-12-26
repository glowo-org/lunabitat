"""Loses the minus sign of the exponent, so the best moment comes before the start."""

import math


def answer(p):
    a, tau, b = p["a"], p["tau"], p["b"]
    t = tau * math.log(b * tau / a)
    return {"t": t, "L": a * math.exp(-t / tau) + b * t}
