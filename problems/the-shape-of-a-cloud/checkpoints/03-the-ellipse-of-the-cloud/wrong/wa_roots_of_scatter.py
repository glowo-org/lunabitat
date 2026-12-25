# The eigenvalues are taken of X^T X, before the division by N: both variances are N times too
# large, and the half-axes sqrt(N) times too long. The direction is right.
import math


def answer(p):
    (a, b), (_, c) = p["S"]
    root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
    lam1, lam2 = (a + c + root) / 2, (a + c - root) / 2
    return {"lams": [lam1, lam2], "axis": [b, lam1 - a], "half": [math.sqrt(lam1), math.sqrt(lam2)]}
