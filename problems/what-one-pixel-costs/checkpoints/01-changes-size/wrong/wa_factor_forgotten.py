"""Makes the power one less and forgets to put the old one in front: s^(n - 1)."""


def answer(p):
    k = p["k"][0] / p["k"][1]
    return {"shrunk": p["s0"], "grown": 1 / p["g"] ** 3, "s1": (1 / k) ** (1 / 3)}
