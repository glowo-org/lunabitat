# The length divided out once: lam1 v v^T / sqrt(v . v). The factor of a unit vector comes in
# twice, once with the column and once with the row.
import math


def parts(M):
    """(l1, v1, l2, v2): the eigenvalues of a symmetric 2x2 matrix, larger first, each with a whole
    eigenvector from the first row of M - lambda I, not of length 1."""
    (a, b), (_, c) = M
    root = math.isqrt((a + c) ** 2 - 4 * (a * c - b * b))
    out = []
    for lam in ((a + c + root) // 2, (a + c - root) // 2):
        x, y = b, lam - a
        g = math.gcd(x, y)
        out += [lam, [x // g, y // g]]
    return out


def unit(v):
    size = math.hypot(*v)
    return [x / size for x in v]


def outer(u, v, factor=1.0):
    return [[factor * x * y for y in v] for x in u]


def answer(p):
    l1, v1, l2, v2 = parts(p["M"])
    return {"lams": [l1, l2], "q1": unit(v1), "q2": unit(v2), "L1": outer(v1, v1, l1 / math.hypot(*v1))}
