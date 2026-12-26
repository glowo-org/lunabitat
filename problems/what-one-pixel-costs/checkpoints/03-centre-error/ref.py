import math


def answer(p):
    x, y, k = p["speed"] * p["time"], p["y"], p["share"][0] / p["share"][1]
    # d = sqrt(q) with q = x^2 + y^2: the slope in x is 1 / (2 sqrt(q)) times 2x, and x grows by `speed` per frame
    return {"rate": p["speed"] * x / math.hypot(x, y), "x1": y * k / math.sqrt(1 - k * k)}
