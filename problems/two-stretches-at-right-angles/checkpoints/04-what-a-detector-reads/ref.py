import math

K = 1 / 20


def eigenvalues(M):
    """Of the symmetric [[a, b], [b, c]], larger first."""
    (a, b), (_, c) = M
    root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
    return (a + c + root) / 2, (a + c - root) / 2


def answer(p):
    """The score of Shi and Tomasi is the smaller eigenvalue; Harris's is
    R = lambda_1 lambda_2 - k (lambda_1 + lambda_2)^2, as the page defines it."""
    l1, l2 = eigenvalues(p["MA"])
    return {"mins": [l2, eigenvalues(p["MB"])[1]], "R": l1 * l2 - K * (l1 + l2) ** 2}
