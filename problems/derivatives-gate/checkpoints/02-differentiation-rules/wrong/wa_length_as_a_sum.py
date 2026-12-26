"""The root of the sum of squares is taken for the sum w + m."""
import math


def answer(p):
    w, m, x1, x2 = (p[k] for k in ("w0", "m", "x1", "x2"))
    top, length = x1 * w + x2 * m, math.hypot(w, m)
    return {"parts": [x1 / (w + m), -top / (w + m) ** 2]}
