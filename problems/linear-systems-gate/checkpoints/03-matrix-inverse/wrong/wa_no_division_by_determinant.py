"""The diagonal swapped and the two signs changed, but nothing divided by det A: the block of N
is det A times the inverse, and its shift is made with that block. The source point is right."""
from fractions import Fraction


def times(B, v):
    return [B[0][0] * v[0] + B[0][1] * v[1], B[1][0] * v[0] + B[1][1] * v[1]]


def parts(p):
    """A, t, the pixel, det A, and the right block and source point."""
    A = [row[:2] for row in p["G"]]
    t = [row[2] for row in p["G"]]
    (a, b), (c, d) = A
    det = Fraction(a * d - b * c)
    B = [[d / det, -b / det], [-c / det, a / det]]
    w = p["pixel"]
    return A, t, w, det, B, times(B, [w[0] - t[0], w[1] - t[1]])


def form(B, s, source):
    return {"N": [[float(v) for v in B[0] + [s[0]]], [float(v) for v in B[1] + [s[1]]]],
            "source": [float(v) for v in source]}


def answer(p):
    A, t, w, det, B, source = parts(p)
    (a, b), (c, d) = A
    block = [[Fraction(d), Fraction(-b)], [Fraction(-c), Fraction(a)]]
    return form(block, [-v for v in times(block, t)], source)
