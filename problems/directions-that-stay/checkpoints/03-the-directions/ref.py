import math


def eigenvalues(A):
    (a, b), (c, d) = A
    trace, det = a + d, a * d - b * c
    root = math.isqrt(trace * trace - 4 * det)
    return (trace - root) // 2, (trace + root) // 2


def null_vector(M):
    """A vector that a singular 2x2 matrix sends to zero: its first row (m, n) that is not zero is the
    one equation m x + n y = 0, and (n, -m) solves it."""
    row = M[0] if any(M[0]) else M[1]
    return [row[1], -row[0]]


def answer(p):
    """For each eigenvalue, the null space of A - lambda I."""
    A = p["A"]
    (a, b), (c, d) = A
    small, large = eigenvalues(A)
    return {"v_small": null_vector([[a - small, b], [c, d - small]]),
            "v_large": null_vector([[a - large, b], [c, d - large]])}
