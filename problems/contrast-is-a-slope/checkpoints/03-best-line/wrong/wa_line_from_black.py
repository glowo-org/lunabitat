"""Draws the line from (0, 0) to the point of the curve: the slope f(x)/x and no intercept."""


def f(p, x):
    return x + p["a"] * x * (1 - x)


def answer(p):
    x = p["x1"]
    return {"line": [f(p, x) / x, 0.0]}
