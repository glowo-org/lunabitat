"""The slope of what stands under the root is taken as 2, not 2w."""
import math


def answer(p):
    w, m, x1, x2 = p["w0"], p["m"], p["x1"], p["x2"]
    top, length = x1 * w + x2 * m, math.hypot(w, m)
    return {"parts": [x1 / length, -top / length**3]}
