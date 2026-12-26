"""Multiplies each speed by the side that it shortens, not by the length of the strip that goes."""


def answer(p):
    w, h, u, v, t = (p[k] for k in ("w", "h", "u", "v", "t"))
    a, b = w - u * t, h - v * t
    return {"strips": [u * a, v * b], "dI": -(u * a + v * b)}
