import math


def eigen(C):
    """The eigenvalues of the symmetric [[a, b], [b, c]], larger first, from
    lambda^2 - (a + c) lambda + (a c - b^2) = 0, and a unit eigenvector of each: (b, lambda - a)
    solves the first row of (C - lambda I) v = 0, and is then divided by its length."""
    (a, b), (_, c) = C
    root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
    out = []
    for lam in ((a + c + root) / 2, (a + c - root) / 2):
        x, y = b, lam - a
        size = math.hypot(x, y)
        out.append((lam, [x / size, y / size]))
    return out


def answer(p):
    """W = C^(-1/2) has the eigenvectors of C and the eigenvalues 1 / sqrt(lambda):
    W = q1 q1^T / sqrt(lam1) + q2 q2^T / sqrt(lam2). A detection p moves to z = W (p - mu)."""
    (l1, q1), (l2, q2) = eigen(p["C"])
    W = [[q1[i] * q1[j] / math.sqrt(l1) + q2[i] * q2[j] / math.sqrt(l2) for j in (0, 1)] for i in (0, 1)]
    out = {"W": W}
    for name in ("a", "b"):
        d = [p[name][0] - p["mu"][0], p[name][1] - p["mu"][1]]
        out["z" + name] = [W[i][0] * d[0] + W[i][1] * d[1] for i in (0, 1)]
    return out
