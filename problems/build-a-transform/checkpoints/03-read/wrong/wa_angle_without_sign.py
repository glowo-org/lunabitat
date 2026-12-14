# The angle found from its cosine alone, acos(a / scale), as the angle between e_1 and its image:
# never negative, so the matrix that turns the negative way gets the wrong sign. The scales are right.
import math


def sign_of(r):
    towards_y = "counter-clockwise" if r["frame"] == "paper" else "clockwise"
    return 1 if r["sense"] == towards_y else -1


def answer(p):
    r = p["read"]
    out = {}
    for name in "AB":
        a, b = r[name][0][0], r[name][1][0]
        out[f"scale_{name}"] = math.hypot(a, b)
        out[f"angle_{name}"] = math.degrees(math.acos(a / math.hypot(a, b)))
    return out
