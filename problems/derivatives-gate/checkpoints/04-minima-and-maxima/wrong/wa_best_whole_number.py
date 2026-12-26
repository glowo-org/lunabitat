"""A table of whole numbers: the lowest and the highest loss next to the two turns."""
import math


def answer(p):
    A, B, C = p["A"], p["B"], p["C"]
    loss = lambda w: (p["N"] + C * w + B * w**2 + A * w**3) / p["D"]
    root = math.sqrt(B * B - 3 * A * C)
    valley = min((f((-B + root) / (3 * A)) for f in (math.floor, math.ceil)), key=loss)
    hump = max((f((-B - root) / (3 * A)) for f in (math.floor, math.ceil)), key=loss)
    return {"valley": valley, "hump": hump, "Lbest": [min(map(loss, (valley, *ends))) for ends in (p["narrow"], p["wide"])]}
