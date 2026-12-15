import math
from fractions import Fraction


def step_determinant(step):
    """What one step does to a signed area, read off the step and not off a product of matrices."""
    kind = step["kind"]
    if kind == "turn":    # moves the sheet: no area changes, nothing is turned over, whatever the angle
        return Fraction(1)
    if kind == "mirror":  # no area changes, and the sheet is turned over
        return Fraction(-1)
    if kind == "shear":   # [[1, k], [0, 1]] or [[1, 0], [k, 1]]: same base, same height
        return Fraction(1)
    if kind == "zoom":    # c I: both sides of the unit square are multiplied by c
        return Fraction(*step["factor"]) ** 2
    (a, b), (c, d) = step["matrix"]
    return Fraction(a * d - b * c)


def answer(p):
    """det(AB) = det A det B: the determinant of the pipeline is the product of its steps'
    determinants, in any order. An area as a ruler measures it is multiplied by its size."""
    chain = p["chain"]
    det = math.prod(step_determinant(s) for s in chain["steps"])
    return {"det": float(det), "area": float(abs(det)) * math.pi * chain["r"] ** 2}
