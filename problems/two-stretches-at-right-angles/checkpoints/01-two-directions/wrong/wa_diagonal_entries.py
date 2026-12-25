# The diagonal of M read as its eigenvalues (true only for a diagonal matrix). The vectors are right.
import math


def answer(p):
    (a, b), (_, c) = p["M"]
    root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
    qs = []
    for lam in ((a + c + root) / 2, (a + c - root) / 2):
        x, y = b, lam - a
        size = math.hypot(x, y)
        qs.append([x / size, y / size])
    return {"lams": [a, c], "q1": qs[0], "q2": qs[1]}
