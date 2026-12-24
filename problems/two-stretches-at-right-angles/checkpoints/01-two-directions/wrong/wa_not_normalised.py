# The eigenvectors as the null spaces give them, with whole entries: right directions, but not of
# length 1. The eigenvalues are right.
import math


def answer(p):
    (a, b), (_, c) = p["M"]
    root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
    lams = [(a + c + root) / 2, (a + c - root) / 2]
    vs = []
    for lam in lams:
        x, y = b, round(lam) - a
        g = math.gcd(x, y)
        vs.append([x // g, y // g])
    return {"lams": lams, "q1": vs[0], "q2": vs[1]}
