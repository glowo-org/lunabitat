from fractions import Fraction


def dot(u, v):
    return sum(Fraction(x) * y for x, y in zip(u, v))


def answer(p):
    a, b = p["a"], p["b"]
    # the leftover b - g a is shortest when it is orthogonal to a: a . (b - g a) = 0
    g = dot(a, b) / dot(a, a)
    return {"g": float(g), "left": [float(y - g * x) for x, y in zip(a, b)]}
