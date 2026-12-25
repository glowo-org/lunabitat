# The pixels are not centred: each row of P itself is dotted with q_1, the pixel is dropped onto the
# line through the grey at (0, 0), and the errors are measured from there.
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
    cloud = p["cloud"]
    _, _, q1, _, _, _ = first_direction(cloud["P"])
    scores = [r[0] * q1[0] + r[1] * q1[1] for r in cloud["P"]]
    rebuilt = [[z * q1[0], z * q1[1]] for z in scores]
    errors = [(r[0] - h[0]) ** 2 + (r[1] - h[1]) ** 2 for r, h in zip(cloud["P"], rebuilt)]
    return {"scores": scores, "back": rebuilt[cloud["k"] - 1], "mse": sum(errors) / len(errors)}
