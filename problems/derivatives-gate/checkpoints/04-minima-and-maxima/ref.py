"""The slope (C + 2B w + 3A w^2) / D is 0 at two places. It climbs through 0 in the valley: the larger root when A is above 0, the
smaller one when A is below. The lowest loss in a range is in the valley or at one of the ends."""
import math


def answer(p):
    A, B, C = p["A"], p["B"], p["C"]
    loss = lambda w: (p["N"] + C * w + B * w**2 + A * w**3) / p["D"]
    root = math.sqrt(B * B - 3 * A * C)
    valley, hump = (-B + root) / (3 * A), (-B - root) / (3 * A)
    return {"valley": valley, "hump": hump, "Lbest": [min(map(loss, (valley, *ends))) for ends in (p["narrow"], p["wide"])]}
