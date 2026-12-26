"""Divides the grey on the screen by the grey in the photo, f(x)/x, at each of the three greys."""


def f(p, x):
    return x + p["a"] * x * (1 - x)


def answer(p):
    x = p["x0"]
    return {"q1": f(p, x + 0.1) / (x + 0.1), "q2": f(p, x + 0.01) / (x + 0.01), "m": f(p, x) / x}
