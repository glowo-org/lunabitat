# The longest gradient over the shortest for kappa: a strong pixel and a weak one, not two directions.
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


def squares(M):
    """The squares of the two singular values of M, larger first: the eigenvalues of M^T M."""
    p, q, r = gram(M)
    root = math.sqrt((p - r) ** 2 + 4 * q * q)
    return (p + r + root) / 2, (p + r - root) / 2


def answer(p):
    B = p["B"]
    B4 = B + [p["g"]]

    def rows(M):
        sizes = [r[0] * r[0] + r[1] * r[1] for r in M]
        return math.sqrt(max(sizes) / min(sizes))

    (_, m2), (_, n2) = squares(B), squares(B4)
    return {"kB": rows(B), "k4": rows(B4), "worst": [1 / math.sqrt(m2), 1 / math.sqrt(n2)]}
