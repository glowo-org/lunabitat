# u u^T A with the eigenvector of A A^T in whole numbers, not divided by its length: every entry of
# the layer is u . u times too large. The two numbers are taken from the eigenvalues and are right.
import math


def answer(p):
    A = p["photo"]["A"]
    g11, g22 = sum(v * v for v in A[0]), sum(v * v for v in A[1])
    g12 = sum(x * y for x, y in zip(A[0], A[1]))
    root = math.sqrt((g11 - g22) ** 2 + 4 * g12 * g12)
    lam1, lam2 = (g11 + g22 + root) / 2, (g11 + g22 - root) / 2
    x, y = round(g12), round(lam1 - g11)
    g = math.gcd(x, y)
    x, y = x // g, y // g               # the eigenvector as a learner writes it: whole, no common factor
    P = [[x * x, x * y], [x * y, y * y]]
    B = [[P[i][0] * A[0][j] + P[i][1] * A[1][j] for j in range(3)] for i in range(2)]
    return {"A1": B, "err2": lam2, "kept": lam1 / (lam1 + lam2)}
