"""The bottom is taken without its root, w^2 + m^2."""
import math


def answer(p):
    w, m, x1, x2 = (p[k] for k in ("w0", "m", "x1", "x2"))
    top, length = x1 * w + x2 * m, math.hypot(w, m)
    return {"parts": [x1 / length**2, -2 * top * w / length**4]}
