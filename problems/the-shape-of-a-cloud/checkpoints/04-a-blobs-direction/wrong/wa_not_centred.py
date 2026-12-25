# The mean is not subtracted: the eigenvectors and eigenvalues are taken of the raw P^T P. Its first
# eigenvector points from the corner of the image towards the blob, not along the blob.
import math


def answer(p):
    points = [(x, y) for y, row in enumerate(p["mask"]) for x, v in enumerate(row) if v]
    a = sum(x * x for x, _ in points)
    b = sum(x * y for x, y in points)
    c = sum(y * y for _, y in points)
    root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
    lam1, lam2 = (a + c + root) / 2, (a + c - root) / 2
    return {"dir": [b, lam1 - a], "ratio": lam1 / lam2}
