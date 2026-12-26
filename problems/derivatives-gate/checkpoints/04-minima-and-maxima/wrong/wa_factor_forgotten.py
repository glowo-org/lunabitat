"""The slope of w^3 is taken as w^2, without the factor 3."""
import math


def answer(p):
    A, B, C = p["A"], p["B"], p["C"]
    loss = lambda w: (p["N"] + C * w + B * w**2 + A * w**3) / p["D"]
    root = math.sqrt(max(0, B * B - A * C))
    valley, hump = (-B + root) / A, (-B - root) / A
    return {"valley": valley, "hump": hump, "Lbest": [min(map(loss, (valley, *ends))) for ends in (p["narrow"], p["wide"])]}
