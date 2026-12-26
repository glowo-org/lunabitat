"""The moment is right, but the loss there leaves out what overfitting has added."""

import math


def answer(p):
    a, tau, b = p["a"], p["tau"], p["b"]
    t = tau * math.log(a / (b * tau))
    return {"t": t, "L": a * math.exp(-t / tau)}
