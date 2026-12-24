# The eigenvalues themselves are given as the half-axes, the larger first, and the far end is the
# larger one times its own eigenvector.
import math


def parts(p):
    """(lam1, q1, lam2, q2, k): the eigenvalues, larger first, with their unit eigenvectors."""
    (a, b), (_, c) = p["M"]
    root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
    out = []
    for lam in ((a + c + root) / 2, (a + c - root) / 2):
        x, y = b, lam - a
        size = math.hypot(x, y)
        out += [lam, [x / size, y / size]]
    return (*out, p["k"])


def answer(p):
    lam1, q1, lam2, q2, k = parts(p)
    return {"half": [lam1, lam2], "far": [lam1 * q1[0], lam1 * q1[1]]}
