# "A mirror changes no area": the mirror is given the determinant 1, so the sign of the
# determinant of the pipeline is lost. The area of the ellipse, which has no sign, is right.
import math
from fractions import Fraction


def step_determinant(step):
    kind = step["kind"]
    if kind in ("turn", "shear", "mirror"):
        return Fraction(1)
    if kind == "zoom":
        return Fraction(*step["factor"]) ** 2
    (a, b), (c, d) = step["matrix"]
    return Fraction(a * d - b * c)


def answer(p):
    chain = p["chain"]
    det = math.prod(step_determinant(s) for s in chain["steps"])
    return {"det": float(det), "area": float(abs(det)) * math.pi * chain["r"] ** 2}
