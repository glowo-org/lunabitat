import math


def unit_eigenvectors(M):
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
    """The slip: the eigenvectors of A A^T for the input directions. Those are the directions of the
    half-axes, on the output side."""
    A = p["A"]
    (a, b), (c, d) = A
    v1, v2 = unit_eigenvectors([[a * a + b * b, a * c + b * d], [a * c + b * d, c * c + d * d]])
    return {"v1": v1, "v2": v2, "a1": times(A, v1), "a2": times(A, v2)}
