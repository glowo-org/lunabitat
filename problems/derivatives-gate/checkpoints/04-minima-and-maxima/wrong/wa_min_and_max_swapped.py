"""The valley and the hump are the wrong way round."""
import math


def answer(p):
    A, B, C = p["A"], p["B"], p["C"]
    loss = lambda w: (p["N"] + C * w + B * w**2 + A * w**3) / p["D"]
    root = math.sqrt(B * B - 3 * A * C)
    hump, valley = (-B + root) / (3 * A), (-B - root) / (3 * A)
    return {"valley": valley, "hump": hump, "Lbest": [min(map(loss, (valley, *ends))) for ends in (p["narrow"], p["wide"])]}
