"""Steps to the darker side, from x0 - h to x0; the number the slopes settle on is the same."""


def f(p, x):
    return x + p["a"] * x * (1 - x)


def answer(p):
    x = p["x0"]
    return {"q1": (f(p, x) - f(p, x - 0.1)) / 0.1, "q2": (f(p, x) - f(p, x - 0.01)) / 0.01, "m": 1 + p["a"] * (1 - 2 * x)}
