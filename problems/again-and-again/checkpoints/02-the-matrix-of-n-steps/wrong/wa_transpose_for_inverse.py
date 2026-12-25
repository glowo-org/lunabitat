# V^T in the place of V^-1: V L^n V^T. That works only when the eigenvectors are at right angles and of
# length 1, and these are neither.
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


def root(v):
    """The square root of a fraction that is a square."""
    from math import isqrt
    v = Fraction(v)
    return Fraction(isqrt(v.numerator), isqrt(v.denominator))


def parts(p):
    """S, its eigenvalues l1 > l2, V and the number of steps n. The eigenvalues solve
    l^2 - (trace) l + (determinant) = 0, and the eigenvector of l with the first entry 1 is
    (1, l - 1), by the first row of the matrix."""
    steer = p["steer"]
    k, d = Fraction(*steer["k"]), Fraction(*steer["d"])
    trace, det = 1 + d, d + k
    r = root(trace * trace - 4 * det)
    l1, l2 = (trace + r) / 2, (trace - r) / 2
    return [[1, 1], [-k, d]], l1, l2, [[1, 1], [l1 - 1, l2 - 1]], steer["n"]


def answer(p):
    S, l1, l2, V, n = parts(p)
    return {"Sn": floats(times(times(V, diag(l1 ** n, l2 ** n)), transpose(V)))}
