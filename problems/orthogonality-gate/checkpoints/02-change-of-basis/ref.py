from fractions import Fraction


def times(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def apply(A, v):
    return [sum(a * x for a, x in zip(row, v)) for row in A]


def inverse(P):
    (a, b), (c, d) = P
    det = Fraction(a * d - b * c)
    return [[d / det, -b / det], [-c / det, a / det]]


def columns(u, v):
    """The matrix with the columns u and v: a basis as the block writes it."""
    return [[u[0], v[0]], [u[1], v[1]]]


def floats(v):
    return [floats(r) for r in v] if isinstance(v, list) else float(v)


def answer(p):
    """E turns marker coordinates into pixel offsets and E^-1 leads back. The map is D on the marker,
    so on offsets it is E D E^-1: into the marker, the map, back out. The vector w has the
    coordinates `w` in the basis of E, so it is E w in pixels and F^-1 E w in the basis of F."""
    E, F = columns(p["e1"], p["e2"]), columns(p["f1"], p["f2"])
    M = times(times(E, p["map"]["D"]), inverse(E))
    return {"M": floats(M), "c2": floats(apply(inverse(F), apply(E, p["w"])))}
