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


def parts(p):
    """F, its smaller eigenvalue d (the larger is 1), V, the start x0 and the number of frames n.
    The first row of (F - l I) v = 0 says (1 - l) x + y = 0, so the eigenvector of l with the first
    entry 1 is (1, l - 1): V has (1, 0) for the eigenvalue 1 and (1, d - 1) for d as its columns."""
    track = p["track"]
    d = Fraction(*track["d"])
    return [[1, 1], [0, d]], d, [[1, 1], [0, d - 1]], track["x0"], track["n"]


def answer(p):
    """The coordinates of x0 in the eigenbasis are c = V^-1 x0. One frame multiplies the first by 1
    and the second by d, so n frames multiply them by 1 and d^n: x_n = V (c1, d^n c2). As n grows,
    d^n goes to 0, and V (c1, 0) is left: the state at rest."""
    F, d, V, x0, n = parts(p)
    c = apply(inverse(V), x0)
    return {"c": floats(c), "xn": floats(apply(V, [c[0], d ** n * c[1]])), "rest": floats(apply(V, [c[0], 0]))}
