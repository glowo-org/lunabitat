# "The long axis goes with the small eigenvalue", the rule of the ellipse x^T M x = k, taken over to
# a cloud: the direction of the largest spread is given as the eigenvector of the smaller eigenvalue.
import math


def answer(p):
    (a, b), (_, c) = p["C"]
    root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
    lam1, lam2 = (a + c + root) / 2, (a + c - root) / 2
    return {"lams": [lam1, lam2], "axis": [b, lam2 - a], "half": [math.sqrt(lam1), math.sqrt(lam2)]}
