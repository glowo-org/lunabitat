# The formula upside down: a . a / a . b, which is 1 / g. The leftover is the one of that gain.
from fractions import Fraction


def dot(u, v):
    return sum(Fraction(x) * y for x, y in zip(u, v))


def answer(p):
    a, b = p["a"], p["b"]
    g = dot(a, a) / dot(a, b)
    return {"g": float(g), "left": [float(y - g * x) for x, y in zip(a, b)]}
