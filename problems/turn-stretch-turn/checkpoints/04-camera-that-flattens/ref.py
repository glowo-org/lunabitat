import math


def answer(p):
    """P P^T has two rows, and its eigenvalues are the squared singular values of P; its eigenvector of
    the larger one is the image direction of the longest drawing. The direction that P sends to zero is
    at a right angle to both rows: their cross product."""
    r1, r2 = p["P"]
    a, b, d = (sum(x * y for x, y in zip(u, v)) for u, v in ((r1, r1), (r1, r2), (r2, r2)))
    mean, gap = (a + d) / 2, math.hypot((a - d) / 2, b)
    look = [r1[1] * r2[2] - r1[2] * r2[1], r1[2] * r2[0] - r1[0] * r2[2], r1[0] * r2[1] - r1[1] * r2[0]]
    return {"sigmas": [math.sqrt(mean + gap), math.sqrt(mean - gap)], "look": look, "u1": [b, mean + gap - a]}
