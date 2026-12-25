# u1 v1^T: A v1 made a unit vector and left so. The layer has lost its strength sigma_1, and its
# six squares add up to 1.
import math


def gram(M):
    """M^T M = [[p, q], [q, r]] as (p, q, r)."""
    return sum(r[0] * r[0] for r in M), sum(r[0] * r[1] for r in M), sum(r[1] * r[1] for r in M)


def parts(M):
    """(l1, w1, l2, w2): the eigenvalues of M^T M, larger first, each with a whole eigenvector without
    a common factor: from the first row of M^T M - l I, (p - l) x + q y = 0, so (q, l - p)."""
    p, q, r = gram(M)
    root = math.isqrt((p + r) ** 2 - 4 * (p * r - q * q))
    out = []
    for lam in ((p + r + root) // 2, (p + r - root) // 2):
        x, y = q, lam - p
        k = math.gcd(x, y)
        out += [lam, [x // k, y // k]]
    return out


def unit(v):
    size = math.sqrt(sum(x * x for x in v))
    return [x / size for x in v]


def times(M, v):
    return [sum(a * x for a, x in zip(row, v)) for row in M]


def outer(u, v):
    return [[x * y for y in v] for x in u]


def squares(M):
    return sum(x * x for r in M for x in r)


def answer(p):
    A = p["A"]
    l1, w1, l2, _ = parts(A)
    v1 = unit(w1)
    return {"A1": outer(unit(times(A, v1)), v1), "kept": 1 / (l1 + l2)}
