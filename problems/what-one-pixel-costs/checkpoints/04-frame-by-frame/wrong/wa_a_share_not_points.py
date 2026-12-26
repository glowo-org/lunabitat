"""Leaves out the factor 100: an IoU from 0 to 1."""


def answer(p):
    w, h, u, v, t = (p[k] for k in ("w", "h", "u", "v", "t"))
    a, b = w - u * t, h - v * t
    shared, both, loss = a * b, 2 * w * h - a * b, u * b + v * a
    return {"parts": [loss / both, shared * loss / both**2]}
