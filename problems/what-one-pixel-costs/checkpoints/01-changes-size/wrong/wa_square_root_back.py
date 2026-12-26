"""Both slopes are right, but on the way back it takes the square root of 2/k for s^3 = 2/k."""


def answer(p):
    k = p["k"][0] / p["k"][1]
    return {"shrunk": 2 * p["s0"], "grown": -2 / p["g"] ** 3, "s1": (2 / k) ** 0.5}
