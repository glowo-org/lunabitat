# The layer of the smaller singular value, built from the other eigenvector of A A^T: the part of
# the patch that the first layer leaves. Then the loss is sigma_1^2 and the share is that of sigma_2.
import math


def answer(p):
    A = p["photo"]["A"]
    g11, g22 = sum(v * v for v in A[0]), sum(v * v for v in A[1])
    g12 = sum(x * y for x, y in zip(A[0], A[1]))
    root = math.sqrt((g11 - g22) ** 2 + 4 * g12 * g12)
    lam1, lam2 = (g11 + g22 + root) / 2, (g11 + g22 - root) / 2
    x, y = g12, lam2 - g11              # the eigenvector of the smaller eigenvalue
    n = x * x + y * y
    P = [[x * x / n, x * y / n], [x * y / n, y * y / n]]
    B = [[P[i][0] * A[0][j] + P[i][1] * A[1][j] for j in range(3)] for i in range(2)]
    return {"A1": B, "err2": lam1, "kept": lam2 / (lam1 + lam2)}
