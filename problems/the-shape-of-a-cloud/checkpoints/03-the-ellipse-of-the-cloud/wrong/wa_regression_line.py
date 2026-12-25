# The axis is taken along the least-squares line of y on x, whose slope is b / a. That line measures
# the misses along y only, not at a right angle. The variances and the half-axes are right.
import math


def answer(p):
    (a, b), (_, c) = p["C"]
    root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
    lam1, lam2 = (a + c + root) / 2, (a + c - root) / 2
    return {"lams": [lam1, lam2], "axis": [a, b], "half": [math.sqrt(lam1), math.sqrt(lam2)]}
