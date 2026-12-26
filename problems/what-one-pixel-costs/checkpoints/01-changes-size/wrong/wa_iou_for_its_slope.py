"""Gives the IoU at the two sizes, not how fast it changes there."""


def answer(p):
    k = p["k"][0] / p["k"][1]
    return {"shrunk": p["s0"] ** 2, "grown": 1 / p["g"] ** 2, "s1": k ** -0.5}
