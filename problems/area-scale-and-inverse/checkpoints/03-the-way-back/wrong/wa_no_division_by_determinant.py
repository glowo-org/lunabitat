# The inverse of the block without the division by the determinant: the diagonal swapped, the
# other two entries with their signs changed, and nothing else. The shift and the point are
# computed with that block, in the right order.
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
    B = [[Fraction(d), Fraction(-b)], [Fraction(-c), Fraction(a)]]
    return affine_map(B, [-v for v in times(B, t)], affine["w"])
