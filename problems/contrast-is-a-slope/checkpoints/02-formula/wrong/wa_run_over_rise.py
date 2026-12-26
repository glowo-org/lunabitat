"""The step over the change on the screen: every slope upside down."""


def f(p, x):
    return x + p["a"] * x * (1 - x)


def answer(p):
    x = p["x0"]
    return {"q1": 0.1 / (f(p, x + 0.1) - f(p, x)), "q2": 0.01 / (f(p, x + 0.01) - f(p, x)), "m": 1 / (1 + p["a"] * (1 - 2 * x))}
