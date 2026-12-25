# "Length 1" taken as "entries that add up to 1": each eigenvector is divided by the sum of the
# sizes of its entries, (1, 2) -> (1/3, 2/3), and not by its length. The eigenvalues are right.
import math


def answer(p):
    (a, b), (_, c) = p["M"]
    root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
    lams = [(a + c + root) / 2, (a + c - root) / 2]
    qs = []
    for lam in lams:
        x, y = b, lam - a
        total = abs(x) + abs(y)
        qs.append([x / total, y / total])
    return {"lams": lams, "q1": qs[0], "q2": qs[1]}
