"""Solves e^(-t / tau) = b tau / a as if the exponent were -t."""

import math


def answer(p):
    a, tau, b = p["a"], p["tau"], p["b"]
    t = math.log(a / (b * tau))
    return {"t": t, "L": a * math.exp(-t / tau) + b * t}
