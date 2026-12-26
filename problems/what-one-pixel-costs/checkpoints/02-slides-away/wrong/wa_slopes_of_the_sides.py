"""Gives how fast the two sides shrink, in pixels, for what the area loses, and adds them."""


def answer(p):
    w, h, u, v, t = (p[k] for k in ("w", "h", "u", "v", "t"))
    a, b = w - u * t, h - v * t
    return {"strips": [u, v], "dI": -(u + v)}
