"""Works out the loss of every whole epoch and takes the best one. The best moment lies between two epochs."""

import math


def answer(p):
    a, tau, b = p["a"], p["tau"], p["b"]
    t = min(range(100), key=lambda k: a * math.exp(-k / tau) + b * k)
    return {"t": t, "L": a * math.exp(-t / tau) + b * t}
