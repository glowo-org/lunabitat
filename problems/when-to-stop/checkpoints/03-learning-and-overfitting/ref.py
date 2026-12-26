"""The slopes of the two parts cancel: a / tau e^(-t / tau) = b."""

import math


def answer(p):
    a, tau, b = p["a"], p["tau"], p["b"]
    t = tau * math.log(a / (b * tau))
    return {"t": t, "L": a * math.exp(-t / tau) + b * t}
