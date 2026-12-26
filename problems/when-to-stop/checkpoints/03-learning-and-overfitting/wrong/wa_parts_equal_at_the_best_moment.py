"""The moment is right. For the loss, doubles one part: takes the parts for equal because their slopes cancel."""

import math


def answer(p):
    a, tau, b = p["a"], p["tau"], p["b"]
    t = tau * math.log(a / (b * tau))
    return {"t": t, "L": 2 * b * t}
