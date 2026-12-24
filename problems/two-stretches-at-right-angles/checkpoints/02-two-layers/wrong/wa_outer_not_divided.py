# The layers built from the eigenvectors with whole entries, lambda v v^T, and not from the unit
# vectors: each layer is v . v times too large.
import math


def answer(p):
    (a, b), (_, c) = p["M"]
    root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
    layers = []
    for lam in ((a + c + root) / 2, (a + c - root) / 2):
        x, y = b, round(lam) - a
        g = math.gcd(x, y)
        v = [x // g, y // g]
        layers.append([[lam * v[i] * v[j] for j in range(2)] for i in range(2)])
    return {"L1": layers[0], "L2": layers[1]}
