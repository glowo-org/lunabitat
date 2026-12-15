"""The middle entry of the cross product with the wrong sign, a1 b3 - a3 b1 instead of
a3 b1 - a1 b3. The camera test and the scaling are then done as they should be, on a vector that
is not perpendicular to the plane. Its length, and so the area, stays right."""
import math


def cross_slipped(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[0] * b[2] - a[2] * b[0], a[0] * b[1] - a[1] * b[0]]


def answer(p):
    A, B, C, E = p["A"], p["B"], p["C"], p["E"]
    c = cross_slipped([b - a for a, b in zip(A, B)], [x - a for a, x in zip(A, C)])
    if sum(x * (e - a) for x, e, a in zip(c, E, A)) < 0:
        c = [-x for x in c]
    length = math.sqrt(sum(x * x for x in c))
    return {"n": [x / length for x in c], "area": length / 2}
