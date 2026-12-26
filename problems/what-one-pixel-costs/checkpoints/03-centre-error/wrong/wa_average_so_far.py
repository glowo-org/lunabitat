"""Shares what the distance has grown so far among the frames: an average, not the slope at this frame."""
import math


def answer(p):
    x, y, k = p["speed"] * p["time"], p["y"], p["share"][0] / p["share"][1]
    d, x1 = math.hypot(x, y), y * k / math.sqrt(1 - k * k)
    return {"rate": (d - y) / p["time"], "x1": x1}
