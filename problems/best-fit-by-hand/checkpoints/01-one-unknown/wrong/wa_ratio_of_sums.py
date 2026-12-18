# The gain as the sum of b over the sum of a: total brightness against total brightness. That
# makes the leftovers add up to zero (orthogonal to the vector of ones), not orthogonal to a. The
# leftover is the one of that gain.
from fractions import Fraction


def answer(p):
    a, b = p["a"], p["b"]
    g = Fraction(sum(b), sum(a))
    return {"g": float(g), "left": [float(y - g * x) for x, y in zip(a, b)]}
