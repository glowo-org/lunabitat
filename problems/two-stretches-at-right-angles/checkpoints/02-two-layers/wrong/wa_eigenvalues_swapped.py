# Each outer product with the eigenvalue of the other direction: lambda_2 q1 q1^T and
# lambda_1 q2 q2^T.
import math


def answer(p):
    (a, b), (_, c) = p["M"]
    root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
    lams = [(a + c + root) / 2, (a + c - root) / 2]
    layers = []
    for lam, other in zip(lams, lams[::-1]):
        x, y = b, lam - a
        size = math.hypot(x, y)
        q = [x / size, y / size]
        layers.append([[other * q[i] * q[j] for j in range(2)] for i in range(2)])
    return {"L1": layers[0], "L2": layers[1]}
