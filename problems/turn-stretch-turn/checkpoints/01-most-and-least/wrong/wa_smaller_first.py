import math


def answer(p):
    """The slip: the two singular values in the wrong order, the smallest stretch at the top."""
    (a, b), (c, d) = p["A"]
    G = [[a * a + c * c, a * b + c * d], [a * b + c * d, b * b + d * d]]
    mean, gap = (G[0][0] + G[1][1]) / 2, math.hypot((G[0][0] - G[1][1]) / 2, G[0][1])
    return {"G": G, "sigmas": [math.sqrt(mean - gap), math.sqrt(mean + gap)]}
