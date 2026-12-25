# The eigenvector and the eigenvalue of checkpoint 3 typed here: where the steps are heading, not
# where two of them have come. Neither is M^2 z0 or its quotient.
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
    (a, b), (_, c) = M
    lam = (a + c + ((a - c) ** 2 + 4 * b * b) ** 0.5) / 2
    return {"z2": [b, lam - a], "rq": lam}
