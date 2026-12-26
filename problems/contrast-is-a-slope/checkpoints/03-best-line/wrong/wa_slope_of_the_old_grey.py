"""Keeps the slope of checkpoint 2, at x0, for the line at x1."""


def f(p, x):
    return x + p["a"] * x * (1 - x)


def slope(p, x):
    return 1 + p["a"] * (1 - 2 * x)


def answer(p):
    x, m = p["x1"], slope(p, p["x0"])
    return {"line": [m, f(p, x) - m * x]}
