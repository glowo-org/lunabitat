# The direction is right, but the two values change places: the larger eigenvalue for the
# smallest error.
import math


def answer(p):
    (a, b), (_, c) = p["M"]
    root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
    lam1, lam2 = (a + c + root) / 2, (a + c - root) / 2
    x, y = b, lam2 - a
    size = math.hypot(x, y)
    return {"dmin": [x / size, y / size], "Emin": lam1, "Emax": lam2}
