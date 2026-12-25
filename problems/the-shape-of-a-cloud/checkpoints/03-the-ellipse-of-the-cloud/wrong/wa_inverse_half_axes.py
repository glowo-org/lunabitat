# The rule of the ellipse x^T M x = 1 of the block before, half-axis = sqrt(1 / lambda), used on C
# itself: the eigenvalues and the direction are right, the half-axes are 1 / sqrt(lambda), the
# longer of the two first.
import math


def answer(p):
    (a, b), (_, c) = p["C"]
    root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
    lam1, lam2 = (a + c + root) / 2, (a + c - root) / 2
    return {"lams": [lam1, lam2], "axis": [b, lam1 - a], "half": [1 / math.sqrt(lam2), 1 / math.sqrt(lam1)]}
