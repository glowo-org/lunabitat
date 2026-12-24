# The layer and the squared distance are right, but the share compares the lengths, not their squares:
# ||A_1|| / ||A|| = sigma_1 / sqrt(sigma_1^2 + sigma_2^2), the root of the right share.
import math


def answer(p):
    A = p["photo"]["A"]
    g11, g22 = sum(v * v for v in A[0]), sum(v * v for v in A[1])
    g12 = sum(x * y for x, y in zip(A[0], A[1]))
    root = math.sqrt((g11 - g22) ** 2 + 4 * g12 * g12)
    lam1, lam2 = (g11 + g22 + root) / 2, (g11 + g22 - root) / 2
    x, y = g12, lam1 - g11
    n = x * x + y * y
    P = [[x * x / n, x * y / n], [x * y / n, y * y / n]]
    A1 = [[P[i][0] * A[0][j] + P[i][1] * A[1][j] for j in range(3)] for i in range(2)]
    return {"A1": A1, "err2": lam2, "kept": math.sqrt(lam1) / math.sqrt(lam1 + lam2)}
