"""Compares the sides, not the areas: takes the IoU for s below 1 and for 1/s above. The slopes of these are right."""


def answer(p):
    k = p["k"][0] / p["k"][1]
    return {"shrunk": 1.0, "grown": -1 / p["g"] ** 2, "s1": (1 / k) ** 0.5}
