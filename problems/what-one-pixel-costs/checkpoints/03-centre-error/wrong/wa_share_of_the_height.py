"""Takes the slope for x/y, the ratio of the two sides, on the way back."""
import math


def answer(p):
    x, y, k = p["speed"] * p["time"], p["y"], p["share"][0] / p["share"][1]
    d, x1 = math.hypot(x, y), y * k / math.sqrt(1 - k * k)
    return {"rate": p["speed"] * x / d, "x1": y * k}
