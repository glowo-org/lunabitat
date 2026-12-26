"""Multiplies by tau where the chain rule divides by it."""

import math


def answer(p):
    a, tau, b = p["a"], p["tau"], p["b"]
    t = tau * math.log(a * tau / b)
    return {"t": t, "L": a * math.exp(-t / tau) + b * t}
