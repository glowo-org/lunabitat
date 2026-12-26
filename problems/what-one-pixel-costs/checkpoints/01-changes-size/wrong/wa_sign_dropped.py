"""Drops the minus sign that the power -2 brings down; the other two are right."""


def answer(p):
    k = p["k"][0] / p["k"][1]
    return {"shrunk": 2 * p["s0"], "grown": 2 / p["g"] ** 3, "s1": (2 / k) ** (1 / 3)}
