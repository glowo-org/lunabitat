"""The power 1/2 does not come down in front: the root has the slope 2w over the length."""
import math


def answer(p):
    w, m, x1, x2 = (p[k] for k in ("w0", "m", "x1", "x2"))
    top, length = x1 * w + x2 * m, math.hypot(w, m)
    return {"parts": [x1 / length, -2 * top * w / length**3]}
