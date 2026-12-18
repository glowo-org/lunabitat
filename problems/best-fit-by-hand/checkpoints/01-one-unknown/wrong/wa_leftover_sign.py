# The leftover taken as fitted minus measured, g a - b. The gain is right.
from fractions import Fraction


def dot(u, v):
    return sum(Fraction(x) * y for x, y in zip(u, v))


def answer(p):
    a, b = p["a"], p["b"]
    g = dot(a, b) / dot(a, a)
    return {"g": float(g), "left": [float(g * x - y) for x, y in zip(a, b)]}
