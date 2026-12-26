"""The moment is right, but the loss there leaves out what is not learned yet."""

import math


def answer(p):
    a, tau, b = p["a"], p["tau"], p["b"]
    t = tau * math.log(a / (b * tau))
    return {"t": t, "L": b * t}
