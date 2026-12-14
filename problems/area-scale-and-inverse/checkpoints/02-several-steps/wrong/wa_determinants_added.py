# The determinants of the steps are the right ones, and they are added where they should be
# multiplied. Both answers follow the sum.
import math
from fractions import Fraction


def step_determinant(step):
    kind = step["kind"]
    if kind in ("turn", "shear"):
        return Fraction(1)
    if kind == "mirror":
        return Fraction(-1)
    if kind == "zoom":
        return Fraction(*step["factor"]) ** 2
    (a, b), (c, d) = step["matrix"]
    return Fraction(a * d - b * c)


def answer(p):
    chain = p["chain"]
    det = sum(step_determinant(s) for s in chain["steps"])
    return {"det": float(det), "area": float(abs(det)) * math.pi * chain["r"] ** 2}
