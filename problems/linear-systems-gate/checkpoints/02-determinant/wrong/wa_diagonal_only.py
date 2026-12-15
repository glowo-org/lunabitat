"""The determinant taken as ad, the product of the diagonal: the two stretch factors that are read
along the axes, as if the other two entries of A moved no area."""
from fractions import Fraction


def signed_area(corners):
    twice = 0
    for (x1, y1), (x2, y2) in zip(corners, corners[1:] + corners[:1]):
        twice += x1 * y2 - x2 * y1
    return Fraction(twice, 2)


def answer(p):
    (a, b, _), (c, d, _) = p["G"]
    det = a * d
    zoom = Fraction(*p["zoom"])
    return {"area": float(det * signed_area(p["box"])), "factor": float(zoom * zoom * det)}
