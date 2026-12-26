"""Solves m x1 + b = f(x1) with a slip of sign: b = m x1 - f(x1); the slope is right."""


def f(p, x):
    return x + p["a"] * x * (1 - x)


def slope(p, x):
    return 1 + p["a"] * (1 - 2 * x)


def answer(p):
    x = p["x1"]
    m = slope(p, x)
    return {"line": [m, m * x - f(p, x)]}
