"""Stops at the step 1/10: the line through two points of the curve."""


def f(p, x):
    return x + p["a"] * x * (1 - x)


def slope(p, x):
    return 1 + p["a"] * (1 - 2 * x)


def answer(p):
    x = p["x1"]
    m = (f(p, x + 0.1) - f(p, x)) / 0.1
    return {"line": [m, f(p, x) - m * x]}
