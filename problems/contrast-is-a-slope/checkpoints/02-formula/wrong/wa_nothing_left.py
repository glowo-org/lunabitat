"""Puts h = 0 before dividing, finds no change on the screen and calls the derivative 0; the two slopes are right."""


def f(p, x):
    return x + p["a"] * x * (1 - x)


def answer(p):
    x = p["x0"]
    q = [(f(p, x + h) - f(p, x)) / h for h in (0.1, 0.01)]
    return {"q1": q[0], "q2": q[1], "m": 0.0}
