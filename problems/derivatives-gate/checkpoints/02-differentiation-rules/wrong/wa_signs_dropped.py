"""The two sizes, without their signs."""
import math


def answer(p):
    w, m, x1, x2 = (p[k] for k in ("w0", "m", "x1", "x2"))
    top, length = x1 * w + x2 * m, math.hypot(w, m)
    return {"parts": [abs(x1) / length, abs(top * w) / length**3]}
