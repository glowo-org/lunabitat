"""Takes the height of the curve at x1 for the intercept, which is the height of the line at x = 0; the slope is right."""


def f(p, x):
    return x + p["a"] * x * (1 - x)


def slope(p, x):
    return 1 + p["a"] * (1 - 2 * x)


def answer(p):
    x = p["x1"]
    return {"line": [slope(p, x), f(p, x)]}
