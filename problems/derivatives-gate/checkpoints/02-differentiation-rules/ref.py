"""z = T / r with T = x1 w + x2 m and r = (w^2 + m^2)^(1/2). T alone changes by x1 for each 1 of w; 1/r has the slope
-1/2 (w^2 + m^2)^(-3/2) times 2w, which is -w / r^3."""
import math


def answer(p):
    w, m = p["w0"], p["m"]
    top, length = p["x1"] * w + p["x2"] * m, math.hypot(w, m)
    return {"parts": [p["x1"] / length, -top * w / length**3]}
