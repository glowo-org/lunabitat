from fractions import Fraction


def inverse(A):
    """The inverse of a matrix with two rows and two columns: the diagonal swapped, the other two
    entries with their signs changed, all four divided by the determinant."""
    (a, b), (c, d) = A
    det = Fraction(a * d - b * c)
    return [[d / det, -b / det], [-c / det, a / det]]


def times(B, v):
    return [B[0][0] * v[0] + B[0][1] * v[1], B[1][0] * v[0] + B[1][1] * v[1]]


def answer(p):
    """w = A z + t is undone step by step, the last step first: take t off, then undo A.
    z = A^-1 (w - t) = A^-1 w - A^-1 t, so the matrix of the way back is [A^-1 | -A^-1 t]."""
    A = [row[:2] for row in p["G"]]
    t = [row[2] for row in p["G"]]
    B = inverse(A)
    s = [-v for v in times(B, t)]
    w = p["pixel"]
    source = times(B, [w[0] - t[0], w[1] - t[1]])
    return {"N": [[float(v) for v in B[0] + [s[0]]], [float(v) for v in B[1] + [s[1]]]],
            "source": [float(v) for v in source]}
