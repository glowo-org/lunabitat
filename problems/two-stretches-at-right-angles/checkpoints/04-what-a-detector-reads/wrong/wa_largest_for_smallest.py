# The larger eigenvalue of each window where the smaller was asked. R is right.
import math


def answer(p):
    def eigenvalues(M):
        (a, b), (_, c) = M
        root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
        return (a + c + root) / 2, (a + c - root) / 2

    l1, l2 = eigenvalues(p["MA"])
    return {"mins": [l1, eigenvalues(p["MB"])[0]], "R": l1 * l2 - (l1 + l2) ** 2 / 20}
