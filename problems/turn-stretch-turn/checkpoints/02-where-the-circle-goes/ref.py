import math


def gram(A):
    (a, b), (c, d) = A
    return [[a * a + c * c, a * b + c * d], [a * b + c * d, b * b + d * d]]


def unit_eigenvectors(M):
    """The unit eigenvectors of a symmetric 2x2 matrix, that of the larger eigenvalue first."""
    (a, b), (_, d) = M
    mean, gap = (a + d) / 2, math.hypot((a - d) / 2, b)
    out = []
    for lam in (mean + gap, mean - gap):
        x, y = (b, lam - a) if abs(b) > 1e-12 else ((1, 0) if abs(lam - a) < abs(lam - d) else (0, 1))
        out.append([x / math.hypot(x, y), y / math.hypot(x, y)])
    return out


def times(A, v):
    return [A[0][0] * v[0] + A[0][1] * v[1], A[1][0] * v[0] + A[1][1] * v[1]]


def answer(p):
    """|A x|^2 = x^T (A^T A) x is largest along the unit eigenvector of the larger eigenvalue of A^T A
    and smallest along the other one; the half-axes of the ellipse are their images."""
    A = p["A"]
    v1, v2 = unit_eigenvectors(gram(A))
    return {"v1": v1, "v2": v2, "a1": times(A, v1), "a2": times(A, v2)}
