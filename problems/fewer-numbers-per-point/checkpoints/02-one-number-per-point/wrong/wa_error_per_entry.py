# ((P - P_hat) ** 2).mean() in numpy: the mean is taken over the 2 N entries of the table and not over
# the N pixels, which gives half of the mean squared error.
import math


def first_direction(P):
    """The mean, the centred table, the unit eigenvectors q_1 and q_2 of C = X^T X / N, and its eigenvalues."""
    n = len(P)
    mean = [sum(r[k] for r in P) / n for k in (0, 1)]
    X = [[r[0] - mean[0], r[1] - mean[1]] for r in P]
    a, b, c = (sum(r[i] * r[j] for r in X) / n for i, j in ((0, 0), (0, 1), (1, 1)))
    root = math.sqrt((a - c) ** 2 + 4 * b * b)
    lam1, lam2 = (a + c + root) / 2, (a + c - root) / 2
    x, y = b, lam1 - a
    if x < 0:
        x, y = -x, -y
    size = math.hypot(x, y)
    return mean, X, [x / size, y / size], [-y / size, x / size], lam1, lam2


def right(p):
    cloud = p["cloud"]
    mean, X, q1, q2, lam1, lam2 = first_direction(cloud["P"])
    scores = [r[0] * q1[0] + r[1] * q1[1] for r in X]
    z = scores[cloud["k"] - 1]
    return {"scores": scores, "back": [mean[0] + z * q1[0], mean[1] + z * q1[1]], "mse": lam2}


def answer(p):
    out = right(p)
    out["mse"] = out["mse"] / 2
    return out
