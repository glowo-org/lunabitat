# The mean of the gradients again, now with each one first turned to the side of the longest, so that
# they do not cancel. It is still not the flow that makes the sum of the squares largest.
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


def one_side_sum(M):
    """The sum of the gradients, each turned to the side of the longest one."""
    top = max(M, key=lambda r: r[0] * r[0] + r[1] * r[1])
    sides = [1 if r[0] * top[0] + r[1] * top[1] >= 0 else -1 for r in M]
    return [sum(s * r[j] for s, r in zip(sides, M)) for j in (0, 1)]


def answer(p):
    A = p["A"]
    l1, _, l2, _ = parts(A)
    g = unit(one_side_sum(A))
    return {"sigmas": [math.sqrt(l1), math.sqrt(l2)], "v1": g, "a1": times(A, g)}
