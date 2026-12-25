import math


def answer(p):
    """|A x|^2 = x^T (A^T A) x, and on unit vectors that form runs between the two eigenvalues of
    G = A^T A: the singular values are their square roots, the larger first."""
    (a, b), (c, d) = p["A"]
    G = [[a * a + c * c, a * b + c * d],
         [a * b + c * d, b * b + d * d]]
    mean, gap = (G[0][0] + G[1][1]) / 2, math.hypot((G[0][0] - G[1][1]) / 2, G[0][1])
    return {"G": G, "sigmas": [math.sqrt(mean + gap), math.sqrt(mean - gap)]}
