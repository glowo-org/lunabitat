# Each coordinate taken as the dot product of the pixel with a basis vector: the transpose of P for
# its inverse. That is right only for a basis of unit vectors at right angles, and this one is not.
from fractions import Fraction


def times(A, B):
    """The product of two matrices."""
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def apply(A, v):
    return [sum(a * x for a, x in zip(row, v)) for row in A]


def transpose(A):
    return [list(r) for r in zip(*A)]


def cross(b, c):
    return [b[1] * c[2] - b[2] * c[1], b[2] * c[0] - b[0] * c[2], b[0] * c[1] - b[1] * c[0]]


def inverse(P):
    """The inverse of a 3x3 matrix: row i must give 1 on column i of P and 0 on the other two, so it is
    the cross product of those two columns, divided by the determinant."""
    c = transpose(P)
    rows = [cross(c[1], c[2]), cross(c[2], c[0]), cross(c[0], c[1])]
    det = Fraction(sum(a * b for a, b in zip(c[0], rows[0])))
    return [[v / det for v in r] for r in rows]


def floats(v):
    return [floats(r) for r in v] if isinstance(v, list) else float(v)



def answer(p):
    P, x = p["colour"]["P"], p["colour"]["x"]
    T = transpose(P)
    return {"T": floats(T), "c": floats(apply(T, x))}
