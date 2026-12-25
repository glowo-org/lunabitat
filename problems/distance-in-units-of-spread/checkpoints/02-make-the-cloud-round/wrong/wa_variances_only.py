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


# Each coordinate divided by its own standard deviation, from the diagonal of C, with the covariance
# ignored: W = diag(1 / sqrt(a), 1 / sqrt(c)). This standardises the coordinates; the cloud stays slanted.
def answer(p):
    (l1, q1), (l2, q2) = eigen(p["C"])
    (a, _), (_, c) = p["C"]
    W = [[1 / math.sqrt(a), 0], [0, 1 / math.sqrt(c)]]
    out = {"W": W}
    for name in ("a", "b"):
        d = [p[name][0] - p["mu"][0], p[name][1] - p["mu"][1]]
        out["z" + name] = [W[i][0] * d[0] + W[i][1] * d[1] for i in (0, 1)]
    return out
