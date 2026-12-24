# The eigenvector as the null space gives it, with whole entries: the right direction, but not a
# shift of length 1. The two values are right.
import math


def answer(p):
    (a, b), (_, c) = p["M"]
    root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
    lam1, lam2 = (a + c + root) / 2, (a + c - root) / 2
    x, y = b, round(lam2) - a
    g = math.gcd(x, y)
    return {"dmin": [x // g, y // g], "Emin": lam2, "Emax": lam1}
