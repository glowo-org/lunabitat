# The variances are read off the diagonal of X^T X: the image axis with the larger one is taken for
# the long axis, and the larger entry is divided by the smaller.


def answer(p):
    points = [(x, y) for y, row in enumerate(p["mask"]) for x, v in enumerate(row) if v]
    n = len(points)
    mx, my = sum(x for x, _ in points) / n, sum(y for _, y in points) / n
    a = sum((x - mx) ** 2 for x, _ in points)
    c = sum((y - my) ** 2 for _, y in points)
    return {"dir": [1, 0] if a > c else [0, 1], "ratio": max(a, c) / min(a, c)}
