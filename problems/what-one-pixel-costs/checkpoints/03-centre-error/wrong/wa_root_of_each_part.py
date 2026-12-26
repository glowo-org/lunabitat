"""Takes the root of a sum for the sum of the roots, d = x + y, which grows by a whole pixel per pixel."""
import math


def answer(p):
    x, y, k = p["speed"] * p["time"], p["y"], p["share"][0] / p["share"][1]
    d, x1 = math.hypot(x, y), y * k / math.sqrt(1 - k * k)
    return {"rate": float(p["speed"]), "x1": x1}
