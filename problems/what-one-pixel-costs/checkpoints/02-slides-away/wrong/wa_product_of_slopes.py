"""Finds the two strips, but takes the slope of the product for the product of the slopes, (-u)(-v)."""


def answer(p):
    w, h, u, v, t = (p[k] for k in ("w", "h", "u", "v", "t"))
    a, b = w - u * t, h - v * t
    return {"strips": [u * b, v * a], "dI": u * v}
