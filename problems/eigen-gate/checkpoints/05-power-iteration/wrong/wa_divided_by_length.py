# The quotient divided by the length of x instead of its square: x . Mx / |x|, which still grows with
# the length of x. The vector is right.
from fractions import Fraction


def apply(A, v):
    return [sum(a * x for a, x in zip(row, v)) for row in A]


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def quotient(M, x):
    """The Rayleigh quotient of x: x . Mx over x . x."""
    return Fraction(dot(x, apply(M, x)), dot(x, x))


def steps(M, n):
    """M^n (1, 0), the long way."""
    x = [1, 0]
    for _ in range(n):
        x = apply(M, x)
    return x


def floats(v):
    return [float(x) for x in v]


def answer(p):
    M = p["M"]
    x = steps(M, 2)
    return {"z2": floats(x), "rq": dot(x, apply(M, x)) / dot(x, x) ** 0.5}
