"""Compares only the two ends of each range, not the valley."""
import math


def answer(p):
    A, B, C = p["A"], p["B"], p["C"]
    loss = lambda w: (p["N"] + C * w + B * w**2 + A * w**3) / p["D"]
    root = math.sqrt(B * B - 3 * A * C)
    valley, hump = (-B + root) / (3 * A), (-B - root) / (3 * A)
    return {"valley": valley, "hump": hump, "Lbest": [min(map(loss, ends)) for ends in (p["narrow"], p["wide"])]}
