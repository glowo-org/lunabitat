def answer(p):
    k = p["k"][0] / p["k"][1]
    # the IoU is s^2 while the object is the smaller one, and s^-2 when it is the larger one
    return {"shrunk": 2 * p["s0"], "grown": -2 / p["g"] ** 3, "s1": (2 / k) ** (1 / 3)}
