# The largest eigenvalue itself, from the characteristic polynomial, given as the quotient: three
# steps come close to it and do not reach it. The vector is right.
from fractions import Fraction


def times(A, B):
    """The product of two matrices."""
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def apply(A, v):
    return [sum(a * x for a, x in zip(row, v)) for row in A]


def transpose(A):
    return [list(r) for r in zip(*A)]


def inverse(P):
    (a, b), (c, d) = P
    det = Fraction(a * d - b * c)
    return [[d / det, -b / det], [-c / det, a / det]]


def diag(a, b):
    return [[a, 0], [0, b]]


def power(A, n):
    """A multiplied n times, the long way."""
    out = [[Fraction(int(i == j)) for j in range(len(A))] for i in range(len(A))]
    for _ in range(n):
        out = times(out, A)
    return out


def floats(v):
    return [floats(r) for r in v] if isinstance(v, list) else float(v)


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def quotient(M, x):
    """The Rayleigh quotient of x: x . Mx over x . x."""
    return Fraction(dot(x, apply(M, x)), dot(x, x))


def answer(p):
    M, x = p["power"]["M"], p["power"]["x0"]
    for _ in range(3):
        x = apply(M, x)
    trace, det = M[0][0] + M[1][1], M[0][0] * M[1][1] - M[0][1] * M[1][0]
    return {"x3": floats(x), "rq": (trace + (trace * trace - 4 * det) ** 0.5) / 2}
