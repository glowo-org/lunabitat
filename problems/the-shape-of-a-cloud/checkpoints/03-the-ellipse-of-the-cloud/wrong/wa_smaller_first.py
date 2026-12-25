# The order of np.linalg.eigh, the smaller eigenvalue first, in both fields that have an order.
import math


def answer(p):
    (a, b), (_, c) = p["C"]
    root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
    lam1, lam2 = (a + c + root) / 2, (a + c - root) / 2
    return {"lams": [lam2, lam1], "axis": [b, lam1 - a], "half": [math.sqrt(lam2), math.sqrt(lam1)]}
