"""Lets only the shared area change: nothing is lost through the area that the two cover together."""


def answer(p):
    w, h, u, v, t = (p[k] for k in ("w", "h", "u", "v", "t"))
    a, b = w - u * t, h - v * t
    shared, both, loss = a * b, 2 * w * h - a * b, u * b + v * a
    return {"parts": [100 * loss / both, 0.0]}
