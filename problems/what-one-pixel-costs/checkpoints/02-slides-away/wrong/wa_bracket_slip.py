"""Multiplies out (w - ut)(h - vt) with -uv t^2 at the end, a slip of sign, and takes the slope of that."""


def answer(p):
    w, h, u, v, t = (p[k] for k in ("w", "h", "u", "v", "t"))
    a, b = w - u * t, h - v * t
    return {"strips": [u * b, v * a], "dI": -(u * h + v * w) - 2 * u * v * t}
