"""Counts what is gone one whole frame later, with the corner only once, in place of the slope at t."""


def answer(p):
    w, h, u, v, t = (p[k] for k in ("w", "h", "u", "v", "t"))
    a, b = w - u * t, h - v * t
    return {"strips": [u * b, v * (a - u)], "dI": (a - u) * (b - v) - a * b}
