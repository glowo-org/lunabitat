# The lengths of the two columns of A taken for its singular values: the lengths of A e_1 and A e_2,
# two flows among all the others. The longer column is then given as A v1, for v1 = e_1 or e_2.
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
    A = p["A"]
    cols = [[r[0] for r in A], [r[1] for r in A]]
    sizes = [math.sqrt(sum(x * x for x in c)) for c in cols]
    j = 0 if sizes[0] >= sizes[1] else 1
    return {"sigmas": sorted(sizes, reverse=True), "v1": [1, 0] if j == 0 else [0, 1], "a1": cols[j]}
