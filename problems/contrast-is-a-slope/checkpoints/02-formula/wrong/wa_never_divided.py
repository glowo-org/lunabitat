"""Gives the changes on the screen without dividing by the step: they shrink to 0."""


def f(p, x):
    return x + p["a"] * x * (1 - x)


def answer(p):
    x = p["x0"]
    return {"q1": f(p, x + 0.1) - f(p, x), "q2": f(p, x + 0.01) - f(p, x), "m": 0.0}
