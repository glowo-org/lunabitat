import math


def answer(p):
    """The slip: A A^T in the place of A^T A. Its eigenvalues are the same, so the singular values
    come out right, and only the matrix is wrong."""
    (a, b), (c, d) = p["A"]
    G = [[a * a + b * b, a * c + b * d], [a * c + b * d, c * c + d * d]]
    mean, gap = (G[0][0] + G[1][1]) / 2, math.hypot((G[0][0] - G[1][1]) / 2, G[0][1])
    return {"G": G, "sigmas": [math.sqrt(mean + gap), math.sqrt(mean - gap)]}
