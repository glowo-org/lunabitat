import math


def answer(p):
    """The pixels of the mask as points (x, y) = (column, row). Their centred table X gives X^T X,
    and a division by N changes neither its eigenvectors nor the ratio of its eigenvalues: the long
    axis is the eigenvector of the larger eigenvalue."""
    points = [(x, y) for y, row in enumerate(p["mask"]) for x, v in enumerate(row) if v]
    n = len(points)
    mx, my = sum(x for x, _ in points) / n, sum(y for _, y in points) / n
    a = sum((x - mx) ** 2 for x, _ in points)
    b = sum((x - mx) * (y - my) for x, y in points)
    c = sum((y - my) ** 2 for _, y in points)
    root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
    lam1, lam2 = (a + c + root) / 2, (a + c - root) / 2
    return {"dir": [b, lam1 - a], "ratio": lam1 / lam2}      # the first row of (X^T X - lam1 I) v = 0
