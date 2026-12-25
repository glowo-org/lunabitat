# The sum of the eigenvalues not squared: lambda_1 lambda_2 - k (lambda_1 + lambda_2). The
# eigenvalues are right.
import math


def answer(p):
    def eigenvalues(M):
        (a, b), (_, c) = M
        root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
        return (a + c + root) / 2, (a + c - root) / 2

    l1, l2 = eigenvalues(p["MA"])
    return {"mins": [l2, eigenvalues(p["MB"])[1]], "R": l1 * l2 - (l1 + l2) / 20}
