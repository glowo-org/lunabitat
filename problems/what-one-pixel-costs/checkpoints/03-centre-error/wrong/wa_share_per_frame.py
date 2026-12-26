"""Sets the slope per frame equal to the share, though the share is per pixel of the slide: speed * x/d = share."""
import math


def answer(p):
    x, y, k = p["speed"] * p["time"], p["y"], p["share"][0] / p["share"][1] / p["speed"]
    return {"rate": p["speed"] * x / math.hypot(x, y), "x1": y * k / math.sqrt(1 - k * k)}
