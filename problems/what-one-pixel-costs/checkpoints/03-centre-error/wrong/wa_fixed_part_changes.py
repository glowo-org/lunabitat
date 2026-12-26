"""Lets y^2 change too: 2y joins the slope of what stands under the root, though y stays."""
import math


def answer(p):
    x, y, k = p["speed"] * p["time"], p["y"], p["share"][0] / p["share"][1]
    d, x1 = math.hypot(x, y), y * k / math.sqrt(1 - k * k)
    return {"rate": (x * p["speed"] + y) / d, "x1": x1}
