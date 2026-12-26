"""Makes the negative power one larger in size, not one less: -2 becomes -1, so the slope of s^-2 is -2 s^-1."""


def answer(p):
    k = p["k"][0] / p["k"][1]
    return {"shrunk": 2 * p["s0"], "grown": -2 / p["g"], "s1": 2 / k}
