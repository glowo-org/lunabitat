# The layer is right, but the singular values are used where their squares belong: sigma_2 for the
# squared distance, and sigma_1 / (sigma_1 + sigma_2) for the share.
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
    s1, s2 = math.sqrt(lam1), math.sqrt(lam2)
    return {"A1": A1, "err2": s2, "kept": s1 / (s1 + s2)}
