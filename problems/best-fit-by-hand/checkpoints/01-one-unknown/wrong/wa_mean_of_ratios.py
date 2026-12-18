# The gain as the mean of the four ratios b_i / a_i: each pixel votes with its own gain, a dark
# pixel as loudly as a bright one. The leftover is the one of that gain.
from fractions import Fraction


def answer(p):
    a, b = p["a"], p["b"]
    g = sum(Fraction(y, x) for x, y in zip(a, b)) / len(a)
    return {"g": float(g), "left": [float(y - g * x) for x, y in zip(a, b)]}
