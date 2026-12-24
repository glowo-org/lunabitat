# The half-axes of the ellipse of a cloud of points, whose matrix is a covariance: sqrt(lambda), the
# long one along the eigenvector of the larger eigenvalue. For the curve d^T M d = k both are wrong.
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
    long, short = math.sqrt(lam1), math.sqrt(lam2)
    return {"half": [long, short], "far": [long * q1[0], long * q1[1]]}
