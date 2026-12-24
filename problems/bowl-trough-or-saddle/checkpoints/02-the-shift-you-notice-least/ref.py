import math


def eigen(M):
    """The eigenvalues of the symmetric [[a, b], [b, c]], larger first, from
    lambda^2 - (a + c) lambda + (a c - b^2) = 0, and a unit eigenvector of each: (b, lambda - a)
    solves the first row of (M - lambda I) v = 0, and is then divided by its length."""
    (a, b), (_, c) = M
    root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
    out = []
    for lam in ((a + c + root) / 2, (a + c - root) / 2):
        x, y = b, lam - a
        size = math.hypot(x, y)
        out.append((lam, [x / size, y / size]))
    return out


def answer(p):
    """With d = s q1 + t q2 the form is lam1 s^2 + lam2 t^2, and a unit shift has s^2 + t^2 = 1:
    the error runs from lam2, at d = q2, to lam1, at d = q1."""
    (lam1, _), (lam2, q2) = eigen(p["M"])
    return {"dmin": q2, "Emin": lam2, "Emax": lam1}
