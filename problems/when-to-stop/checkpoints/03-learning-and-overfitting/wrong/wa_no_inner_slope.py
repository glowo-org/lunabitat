"""Takes e^(-t / tau) for its own slope, up to the sign: the factor 1 / tau of the chain rule is left out."""

import math


def answer(p):
    a, tau, b = p["a"], p["tau"], p["b"]
    t = tau * math.log(a / b)
    return {"t": t, "L": a * math.exp(-t / tau) + b * t}
