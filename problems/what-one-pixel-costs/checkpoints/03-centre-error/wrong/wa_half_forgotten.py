"""Brings no 1/2 down from the power: the slope of a root is taken for 1/d."""
import math


def answer(p):
    x, y, k = p["speed"] * p["time"], p["y"], p["share"][0] / p["share"][1]
    d, x1 = math.hypot(x, y), y * k / math.sqrt(1 - k * k)
    return {"rate": 2 * x * p["speed"] / d, "x1": y * k / math.sqrt(4 - k * k)}
