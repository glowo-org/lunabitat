# u_1 v_1^T alone: the pattern of the first layer without its singular value, so every entry is
# sigma_1 times too small. The two numbers are taken from the eigenvalues and are right.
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
    s1 = math.sqrt(lam1)
    B = [[(P[i][0] * A[0][j] + P[i][1] * A[1][j]) / s1 for j in range(3)] for i in range(2)]
    return {"A1": B, "err2": lam2, "kept": lam1 / (lam1 + lam2)}
