"""Takes the slope of what stands under the root, 2x, and forgets the root."""
import math


def answer(p):
    x, y, k = p["speed"] * p["time"], p["y"], p["share"][0] / p["share"][1]
    d, x1 = math.hypot(x, y), y * k / math.sqrt(1 - k * k)
    return {"rate": 2 * x * p["speed"], "x1": k / 2}
