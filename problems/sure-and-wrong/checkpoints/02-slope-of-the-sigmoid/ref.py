import math


def answer(p):
    s = p["s"][0] / p["s"][1]
    q = 1 / (1 + p["k"])  # 1 - p at the score ln k
    # the slope is p (1 - p): the two probabilities with this product and the sum 1
    root = math.sqrt(1 / 4 - s)
    z = math.log((1 / 2 + root) / (1 / 2 - root))
    return {"slope": q * (1 - q), "zs": [-z, z]}
