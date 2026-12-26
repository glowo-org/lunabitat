"""Puts the power in front and forgets to make it one less: n s^n."""


def answer(p):
    k = p["k"][0] / p["k"][1]
    return {"shrunk": 2 * p["s0"] ** 2, "grown": -2 / p["g"] ** 2, "s1": (2 / k) ** 0.5}
