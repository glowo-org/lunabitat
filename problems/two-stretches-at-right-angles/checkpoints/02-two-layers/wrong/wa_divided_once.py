# The length divided out once: lambda v v^T / sqrt(n), with n = v . v. The factor 1 / sqrt(n) of a
# unit vector comes in twice, once with the column and once with the row.
import math


def answer(p):
    (a, b), (_, c) = p["M"]
    root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
    layers = []
    for lam in ((a + c + root) / 2, (a + c - root) / 2):
        x, y = b, round(lam) - a
        g = math.gcd(x, y)
        v = [x // g, y // g]
        size = math.hypot(*v)
        layers.append([[lam * v[i] * v[j] / size for j in range(2)] for i in range(2)])
    return {"L1": layers[0], "L2": layers[1]}
