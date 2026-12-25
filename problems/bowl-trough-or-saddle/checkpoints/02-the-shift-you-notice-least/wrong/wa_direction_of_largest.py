# The two values are right, but the shift given is the eigenvector of the larger eigenvalue: the
# direction in which a shift is noticed most.
import math


def answer(p):
    (a, b), (_, c) = p["M"]
    root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
    lam1, lam2 = (a + c + root) / 2, (a + c - root) / 2
    x, y = b, lam1 - a
    size = math.hypot(x, y)
    return {"dmin": [x / size, y / size], "Emin": lam2, "Emax": lam1}
