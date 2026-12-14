# The inverse of the block with its diagonal left in place: [[a, -b], [-c, d]] / det, the signs
# changed and the division made, but a and d not swapped. The shift and the point are computed
# with that block, in the right order.
from fractions import Fraction


def times(B, v):
    return [B[0][0] * v[0] + B[0][1] * v[1], B[1][0] * v[0] + B[1][1] * v[1]]


def affine_map(B, shift, w):
    """The matrix [B | shift] as the form takes it, and where that map sends the point w."""
    point = [x + s for x, s in zip(times(B, w), shift)]
    return {"inverse": [[float(v) for v in B[0] + [shift[0]]], [float(v) for v in B[1] + [shift[1]]]],
            "point": [float(v) for v in point]}


def answer(p):
    affine = p["affine"]
    (a, b), (c, d) = [row[:2] for row in affine["G"]]
    t = [row[2] for row in affine["G"]]
    det = Fraction(a * d - b * c)
    B = [[a / det, -b / det], [-c / det, d / det]]
    return affine_map(B, [-v for v in times(B, t)], affine["w"])
