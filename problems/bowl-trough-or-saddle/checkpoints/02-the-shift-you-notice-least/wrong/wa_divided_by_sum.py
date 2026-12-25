# The eigenvector is divided by the sum of the sizes of its entries instead of by its length:
# (1, -2) becomes (1/3, -2/3), which is shorter than 1.
import math


def answer(p):
    (a, b), (_, c) = p["M"]
    root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
    lam1, lam2 = (a + c + root) / 2, (a + c - root) / 2
    x, y = b, lam2 - a
    total = abs(x) + abs(y)
    return {"dmin": [x / total, y / total], "Emin": lam2, "Emax": lam1}
