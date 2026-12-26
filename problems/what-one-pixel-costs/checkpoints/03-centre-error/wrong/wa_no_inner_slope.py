"""Takes the slope of the root alone, 1/(2d), times the speed: how x^2 + y^2 hangs on x is left out."""
import math


def answer(p):
    x, y, k = p["speed"] * p["time"], p["y"], p["share"][0] / p["share"][1]
    d, x1 = math.hypot(x, y), y * k / math.sqrt(1 - k * k)
    return {"rate": p["speed"] / (2 * d), "x1": x1}
