# One product too many: z_0 counted as the first step, so the vector is M^3 z0, with its quotient.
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
    x = steps(M, 3)
    return {"z2": floats(x), "rq": float(quotient(M, x))}
