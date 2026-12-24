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
    """The blur B of the ring, its second eigenvalue 1 - 3a, the pixels, their mean, their details
    (each pixel minus the mean) and the number of passes k."""
    blur = p["blur"]
    a = Fraction(*blur["a"])
    B = [[1 - 2 * a if i == j else a for j in range(3)] for i in range(3)]
    x = blur["x"]
    mean = Fraction(sum(x), 3)
    return B, a, 1 - 3 * a, x, mean, [v - mean for v in x], blur["k"]


def answer(p):
    """A flat image stays as it is (eigenvalue 1), and a pattern that sums to 0 is multiplied by
    1 - 3a. So the mean stays and each pixel's difference from it is multiplied by (1 - 3a)^k."""
    B, a, lam, x, mean, detail, k = parts(p)
    f = lam ** k
    return {"xk": floats([mean + f * v for v in detail]), "detail": float(f)}
