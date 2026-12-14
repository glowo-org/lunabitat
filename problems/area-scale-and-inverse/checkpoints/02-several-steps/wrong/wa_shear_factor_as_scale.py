# "A shear with the factor k multiplies areas by k": the shear is given the determinant k, not 1.
# Both answers follow it.
import math
from fractions import Fraction


def step_determinant(step):
    kind = step["kind"]
    if kind == "turn":
        return Fraction(1)
    if kind == "mirror":
        return Fraction(-1)
    if kind == "shear":
        return Fraction(*step["factor"])
    if kind == "zoom":
        return Fraction(*step["factor"]) ** 2
    (a, b), (c, d) = step["matrix"]
    return Fraction(a * d - b * c)


def answer(p):
    chain = p["chain"]
    det = math.prod(step_determinant(s) for s in chain["steps"])
    return {"det": float(det), "area": float(abs(det)) * math.pi * chain["r"] ** 2}
