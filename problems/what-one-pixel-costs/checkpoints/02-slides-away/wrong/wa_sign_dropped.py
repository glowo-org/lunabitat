"""Gives the loss as a positive slope, though the shared area falls; the strips are right."""


def answer(p):
    w, h, u, v, t = (p[k] for k in ("w", "h", "u", "v", "t"))
    a, b = w - u * t, h - v * t
    return {"strips": [u * b, v * a], "dI": u * b + v * a}
