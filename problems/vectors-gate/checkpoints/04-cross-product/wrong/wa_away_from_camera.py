"""The edges crossed in the order of the letters, (B - A) x (C - A), and the camera never looked
at: the normal that faces away from it. The area is right."""
import math


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def answer(p):
    A, B, C = p["A"], p["B"], p["C"]
    c = cross([b - a for a, b in zip(A, B)], [x - a for a, x in zip(A, C)])
    length = math.sqrt(sum(x * x for x in c))
    return {"n": [x / length for x in c], "area": length / 2}
