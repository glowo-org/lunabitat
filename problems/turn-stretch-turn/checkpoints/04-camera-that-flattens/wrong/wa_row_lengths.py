import math


def answer(p):
    """The slip: the diagonal of P P^T, the squared lengths of the two rows, read as its eigenvalues."""
    r1, r2 = p["P"]
    a, b, d = (sum(x * y for x, y in zip(u, v)) for u, v in ((r1, r1), (r1, r2), (r2, r2)))
    mean, gap = (a + d) / 2, math.hypot((a - d) / 2, b)
    look = [r1[1] * r2[2] - r1[2] * r2[1], r1[2] * r2[0] - r1[0] * r2[2], r1[0] * r2[1] - r1[1] * r2[0]]
    return {"sigmas": sorted((math.sqrt(a), math.sqrt(d)), reverse=True), "look": look, "u1": [b, mean + gap - a]}
