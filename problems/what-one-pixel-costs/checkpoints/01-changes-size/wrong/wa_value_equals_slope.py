"""Looks for the size at which the IoU itself is k, not its slope -k; the two slopes are right."""


def answer(p):
    k = p["k"][0] / p["k"][1]
    return {"shrunk": 2 * p["s0"], "grown": -2 / p["g"] ** 3, "s1": k ** -0.5}
