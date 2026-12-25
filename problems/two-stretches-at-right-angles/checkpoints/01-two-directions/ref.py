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
    (lam1, q1), (lam2, q2) = eigen(p["M"])
    return {"lams": [lam1, lam2], "q1": q1, "q2": q2}
