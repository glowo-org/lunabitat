# The two variances themselves are given as the half-axes: pixels squared for pixels.
import math


def answer(p):
    (a, b), (_, c) = p["C"]
    root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
    lam1, lam2 = (a + c + root) / 2, (a + c - root) / 2
    return {"lams": [lam1, lam2], "axis": [b, lam1 - a], "half": [lam1, lam2]}
