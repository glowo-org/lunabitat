from fractions import Fraction


def times(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def apply(A, v):
    return [sum(a * x for a, x in zip(row, v)) for row in A]


def transpose(A):
    return [list(r) for r in zip(*A)]


def inverse(P):
    (a, b), (c, d) = P
    det = Fraction(a * d - b * c)
    return [[d / det, -b / det], [-c / det, a / det]]


def floats(v):
    return [floats(r) for r in v] if isinstance(v, list) else float(v)


def basis(own):
    """P: the basis vectors u and v as its columns."""
    u, v = own["u"], own["v"]
    return [[u[0], v[0]], [u[1], v[1]]]


def answer(p):
    """P turns (u, v) coordinates into the usual ones and P^-1 leads back. Forward: the matrix in the
    basis is P^-1 A P, and the point where x lands has the (u, v) coordinates P^-1 A x. Reversed: the
    usual matrix is P D P^-1, and the point with the (u, v) coordinates c lands on P D c."""
    own = p["own"]
    P = basis(own)
    Pinv = inverse(P)
    if own["mode"] == "forward":
        A, x = own["A"], own["x"]
        return {"M": floats(times(times(Pinv, A), P)), "w": floats(apply(Pinv, apply(A, x)))}
    D, c = own["D"], own["c"]
    return {"M": floats(times(times(P, D), Pinv)), "w": floats(apply(P, apply(D, c)))}
