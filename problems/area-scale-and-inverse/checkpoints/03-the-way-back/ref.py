from fractions import Fraction


def inverse_2x2(A):
    """Swap the diagonal, change the sign of the other two entries, divide by the determinant."""
    (a, b), (c, d) = A
    det = Fraction(a * d - b * c)
    return [[d / det, -b / det], [-c / det, a / det]]


def times(B, v):
    return [B[0][0] * v[0] + B[0][1] * v[1], B[1][0] * v[0] + B[1][1] * v[1]]


def answer(p):
    """The map z -> A z + t is undone by taking t off first and undoing A after that:
    z = A^-1 (w - t) = A^-1 w - A^-1 t, the matrix [A^-1 | -A^-1 t]."""
    affine = p["affine"]
    A = [row[:2] for row in affine["G"]]
    t = [row[2] for row in affine["G"]]
    w = affine["w"]
    Ainv = inverse_2x2(A)
    shift = [-v for v in times(Ainv, t)]
    point = times(Ainv, [w[0] - t[0], w[1] - t[1]])
    return {"inverse": [[float(v) for v in Ainv[0] + [shift[0]]], [float(v) for v in Ainv[1] + [shift[1]]]],
            "point": [float(v) for v in point]}
