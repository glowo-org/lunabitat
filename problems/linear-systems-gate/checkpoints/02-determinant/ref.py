from fractions import Fraction


def signed_area(corners):
    """Half the sum of the cross products of consecutive corners (the shoelace sum): positive when
    the corners turn as (0, 0), (1, 0), (0, 1) do."""
    twice = 0
    for (x1, y1), (x2, y2) in zip(corners, corners[1:] + corners[:1]):
        twice += x1 * y2 - x2 * y1
    return Fraction(twice, 2)


def answer(p):
    """The shift moves a shape without changing its area, so only the block A counts, and A
    multiplies every signed area by det A = ad - bc. A scaling of the output by c multiplies both sides
    of every small square by c, so every area by c^2 (the determinant of c times the identity),
    and the determinant of two steps is the product of their determinants."""
    (a, b, _), (c, d, _) = p["G"]
    det = a * d - b * c
    zoom = Fraction(*p["zoom"])
    return {"area": float(det * signed_area(p["box"])), "factor": float(zoom * zoom * det)}
