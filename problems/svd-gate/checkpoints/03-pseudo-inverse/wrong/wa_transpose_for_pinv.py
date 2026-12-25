# The transpose taken for the pseudo-inverse, for the window and for its edge: A^T leads back to the
# plane of flows, but it multiplies by each singular value where A+ divides.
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


def pinv(M):
    """(M^T M)^-1 M^T for a matrix with two independent columns."""
    p, q, r = gram(M)
    det = p * r - q * q
    return [[(r * a - q * b) / det for a, b in M], [(p * b - q * a) / det for a, b in M]]


def edge_flow(A, b):
    """A1+ b for A1 = sigma_1 u1 v1^T: v1 (u1 . b) / sigma_1 = v1 (A v1 . b) / sigma_1^2."""
    l1, w1, _, _ = parts(A)
    v1 = unit(w1)
    c = sum(x * y for x, y in zip(times(A, v1), b))
    return [x * c / l1 for x in v1]


def answer(p):
    A, b = p["A"], p["b"]
    At = [[r[0] for r in A], [r[1] for r in A]]
    _, w1, _, _ = parts(A)
    v1 = unit(w1)
    c = sum(x * y for x, y in zip(times(A, v1), b))
    return {"Ap": At, "f": times(At, b), "f1": [x * c for x in v1]}
