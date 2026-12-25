# Each eigenvector divided by the sum of the sizes of its entries instead of by its length. The layer
# is right.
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
    q1 = unit(v1)
    return {"lams": [l1, l2], "q1": [x / (abs(v1[0]) + abs(v1[1])) for x in v1],
            "q2": [x / (abs(v2[0]) + abs(v2[1])) for x in v2], "L1": outer(q1, q1, l1)}
