# "A zoom by c multiplies areas by c": the zoom is given the determinant c, not c^2 (the slip
# det(cA) = c det A for a matrix with two rows and two columns). Both answers follow it.
import math
from fractions import Fraction


def step_determinant(step):
    kind = step["kind"]
    if kind in ("turn", "shear"):
        return Fraction(1)
    if kind == "mirror":
        return Fraction(-1)
    if kind == "zoom":
        return Fraction(*step["factor"])
    (a, b), (c, d) = step["matrix"]
    return Fraction(a * d - b * c)


def answer(p):
    chain = p["chain"]
    det = math.prod(step_determinant(s) for s in chain["steps"])
    return {"det": float(det), "area": float(abs(det)) * math.pi * chain["r"] ** 2}
