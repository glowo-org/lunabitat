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


# The other whitening, Lambda^(-1/2) Q^T with the eigenvectors of checkpoint 3 in the columns of Q (q1 with
# a positive first entry, q2 = q1 turned by a right angle): it makes the cloud round too, but it turns it.
def answer(p):
    (l1, q1), (l2, q2) = eigen(p["C"])
    q1 = [-v for v in q1] if q1[0] < 0 else q1
    q2 = [-q1[1], q1[0]]
    W = [[q1[0] / math.sqrt(l1), q1[1] / math.sqrt(l1)], [q2[0] / math.sqrt(l2), q2[1] / math.sqrt(l2)]]
    out = {"W": W}
    for name in ("a", "b"):
        d = [p[name][0] - p["mu"][0], p[name][1] - p["mu"][1]]
        out["z" + name] = [W[i][0] * d[0] + W[i][1] * d[1] for i in (0, 1)]
    return out
