# a^2 + b^2 without the square root given as the scale: that is the factor on areas, not on
# lengths. The angles are right.
import math


def sign_of(r):
    towards_y = "counter-clockwise" if r["frame"] == "paper" else "clockwise"
    return 1 if r["sense"] == towards_y else -1


def answer(p):
    r = p["read"]
    out = {}
    for name in "AB":
        a, b = r[name][0][0], r[name][1][0]
        out[f"scale_{name}"] = a * a + b * b
        out[f"angle_{name}"] = sign_of(r) * math.degrees(math.atan2(b, a))
    return out
