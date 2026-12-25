import math


def eigen(C):
    (a, b), (_, c) = C
    root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
    out = []
    for lam in ((a + c + root) / 2, (a + c - root) / 2):
        x, y = b, lam - a
        size = math.hypot(x, y)
        out.append((lam, [x / size, y / size]))
    return out


# The two new eigenvalues on the wrong eigenvectors: 1 / sqrt(lam2) along q1, 1 / sqrt(lam1) along q2.
def answer(p):
    (l1, q1), (l2, q2) = eigen(p["C"])
    W = [[q1[i] * q1[j] / math.sqrt(l2) + q2[i] * q2[j] / math.sqrt(l1) for j in (0, 1)] for i in (0, 1)]
    out = {"W": W}
    for name in ("a", "b"):
        d = [p[name][0] - p["mu"][0], p[name][1] - p["mu"][1]]
        out["z" + name] = [W[i][0] * d[0] + W[i][1] * d[1] for i in (0, 1)]
    return out
