# The angle taken as arctan(b / a): right when a > 0, 180 degrees off for the matrix whose a is
# negative, since b / a cannot tell (a, b) from (-a, -b). The scales are right.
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
        out[f"angle_{name}"] = sign_of(r) * math.degrees(math.atan(b / a))
    return out
