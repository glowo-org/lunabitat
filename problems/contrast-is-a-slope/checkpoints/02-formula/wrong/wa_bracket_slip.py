"""Leaves h as a letter, but writes 1 - (x0 + h) as 1 - x0 + h (or (x0 + h)^2 as x0^2 + h^2): what is left for
h = 0 is 1 + a at every grey. The two slopes, worked out with numbers, are right."""


def f(p, x):
    return x + p["a"] * x * (1 - x)


def answer(p):
    x = p["x0"]
    q = [(f(p, x + h) - f(p, x)) / h for h in (0.1, 0.01)]
    return {"q1": q[0], "q2": q[1], "m": 1 + p["a"]}
