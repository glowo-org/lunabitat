"""Forgets the factor I in the second part, and one of the two U below it: the same number twice."""


def answer(p):
    w, h, u, v, t = (p[k] for k in ("w", "h", "u", "v", "t"))
    a, b = w - u * t, h - v * t
    shared, both, loss = a * b, 2 * w * h - a * b, u * b + v * a
    return {"parts": [100 * loss / both, 100 * loss / both]}
