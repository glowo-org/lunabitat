"""The length of the cross product given as the area: that is the parallelogram, twice the
triangle. The normal is right."""
import math


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def answer(p):
    A, B, C, E = p["A"], p["B"], p["C"], p["E"]
    c = cross([b - a for a, b in zip(A, B)], [x - a for a, x in zip(A, C)])
    if sum(x * (e - a) for x, e, a in zip(c, E, A)) < 0:
        c = [-x for x in c]
    length = math.sqrt(sum(x * x for x in c))
    return {"n": [x / length for x in c], "area": length}
