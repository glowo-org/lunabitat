"""Works out the worth at every whole second and takes the best one. The best moment lies between two seconds."""

import math


def answer(p):
    c, r, n = p["c"], p["r"], p["n"]
    worth = lambda t: (c + r * t) * math.exp(-t / n)
    t = max(range(100), key=worth)
    return {"t": t, "V": worth(t), "c0": r * n}
