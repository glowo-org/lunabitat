# The two unit eigenvectors in the wrong places: q1 belongs to the smaller eigenvalue, q2 to the
# larger. The same comes out of the classic slip of *Directions That Stay*, a row of M - lambda I
# typed as the eigenvector: for a symmetric matrix that row is perpendicular to the eigenvector,
# so it is the other one.
import math


def answer(p):
    (a, b), (_, c) = p["M"]
    root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
    lams = [(a + c + root) / 2, (a + c - root) / 2]
    qs = []
    for lam in lams:
        x, y = a - lam, b                       # a row of M - lambda I, not what it sends to 0
        size = math.hypot(x, y)
        qs.append([x / size, y / size])
    return {"lams": lams, "q1": qs[0], "q2": qs[1]}
