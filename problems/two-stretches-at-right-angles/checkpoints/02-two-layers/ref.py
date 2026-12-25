import math


def answer(p):
    """Each layer is lambda q q^T for a unit eigenvector q of M: entry (i, j) is lambda q_i q_j."""
    (a, b), (_, c) = p["M"]
    root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
    layers = []
    for lam in ((a + c + root) / 2, (a + c - root) / 2):
        x, y = b, lam - a                       # the first row of (M - lambda I) v = 0
        size = math.hypot(x, y)
        q = [x / size, y / size]
        layers.append([[lam * q[i] * q[j] for j in range(2)] for i in range(2)])
    return {"L1": layers[0], "L2": layers[1]}
