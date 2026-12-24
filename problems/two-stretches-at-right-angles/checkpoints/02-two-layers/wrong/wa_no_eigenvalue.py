# The outer products alone, q q^T, without their eigenvalues.
import math


def answer(p):
    (a, b), (_, c) = p["M"]
    root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
    layers = []
    for lam in ((a + c + root) / 2, (a + c - root) / 2):
        x, y = b, lam - a
        size = math.hypot(x, y)
        q = [x / size, y / size]
        layers.append([[q[i] * q[j] for j in range(2)] for i in range(2)])
    return {"L1": layers[0], "L2": layers[1]}
