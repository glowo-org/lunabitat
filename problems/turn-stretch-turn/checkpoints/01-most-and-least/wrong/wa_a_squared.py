import math


def answer(p):
    """The slip: A times A, without the transpose. The singular values are worked out rightly."""
    (a, b), (c, d) = p["A"]
    G = [[a * a + c * c, a * b + c * d], [a * b + c * d, b * b + d * d]]
    mean, gap = (G[0][0] + G[1][1]) / 2, math.hypot((G[0][0] - G[1][1]) / 2, G[0][1])
    return {"G": [[a * a + b * c, a * b + b * d], [c * a + d * c, c * b + d * d]],
            "sigmas": [math.sqrt(mean + gap), math.sqrt(mean - gap)]}
