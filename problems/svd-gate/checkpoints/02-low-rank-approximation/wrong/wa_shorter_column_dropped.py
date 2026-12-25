# The shorter column of A set to 0: a matrix of rank 1, an edge along an axis of the image. Its
# share is that of the longer column.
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
    pp, _, rr = gram(A)
    short = 0 if pp < rr else 1
    return {"A1": [[0 if j == short else x for j, x in enumerate(r)] for r in A], "kept": max(pp, rr) / (pp + rr)}
