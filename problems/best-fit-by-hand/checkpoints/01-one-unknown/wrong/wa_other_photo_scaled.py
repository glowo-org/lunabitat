# The two photos taken the other way round: the gain that takes b to a, a . b / b . b, with its
# leftover a - g b. It is not 1 / g either.
from fractions import Fraction


def dot(u, v):
    return sum(Fraction(x) * y for x, y in zip(u, v))


def answer(p):
    a, b = p["a"], p["b"]
    g = dot(a, b) / dot(b, b)
    return {"g": float(g), "left": [float(x - g * y) for x, y in zip(a, b)]}
