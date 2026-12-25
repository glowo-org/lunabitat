# Ordinary least squares with the second entry of d fixed to 1, made a unit vector afterwards:
# another problem, with another answer.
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


def answer(p):
    B = p["B"]
    pp, q, _ = gram(B)
    d = unit([-q / pp, 1])
    return {"d": d, "miss": times(B, d)}
