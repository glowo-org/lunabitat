"""The camera tested from the origin: the product (B - A) x (C - A) is kept or turned round by the
sign of its dot product with E, not with E - A, as if the camera point were an arrow. The area is right."""
import math


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def answer(p):
    A, B, C, E = p["A"], p["B"], p["C"], p["E"]
    c = cross([b - a for a, b in zip(A, B)], [x - a for a, x in zip(A, C)])
    if sum(x * e for x, e in zip(c, E)) < 0:
        c = [-x for x in c]
    length = math.sqrt(sum(x * x for x in c))
    return {"n": [x / length for x in c], "area": length / 2}
