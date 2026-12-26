"""Uses the key `log` of a pocket calculator, which is the logarithm to the base 10."""

import math


def answer(p):
    a, tau, b = p["a"], p["tau"], p["b"]
    t = tau * math.log10(a / (b * tau))
    return {"t": t, "L": a * math.exp(-t / tau) + b * t}
