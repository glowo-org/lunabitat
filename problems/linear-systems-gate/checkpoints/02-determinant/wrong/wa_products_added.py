"""The determinant taken as ad + bc: the two products added, where the second is subtracted."""
from fractions import Fraction


def signed_area(corners):
    twice = 0
    for (x1, y1), (x2, y2) in zip(corners, corners[1:] + corners[:1]):
        twice += x1 * y2 - x2 * y1
    return Fraction(twice, 2)


def answer(p):
    (a, b, _), (c, d, _) = p["G"]
    det = a * d + b * c
    zoom = Fraction(*p["zoom"])
    return {"area": float(det * signed_area(p["box"])), "factor": float(zoom * zoom * det)}
