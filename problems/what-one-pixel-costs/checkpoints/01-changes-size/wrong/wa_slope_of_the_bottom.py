"""Takes the slope of the bottom of 1/s^2 and leaves it at the bottom: 1/(2s)."""


def answer(p):
    k = p["k"][0] / p["k"][1]
    return {"shrunk": 2 * p["s0"], "grown": 1 / (2 * p["g"]), "s1": 1 / (2 * k)}
