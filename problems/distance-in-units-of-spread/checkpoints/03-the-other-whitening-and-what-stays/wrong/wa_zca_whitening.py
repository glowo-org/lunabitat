import math


def eigen(C):
    """The eigenvalues of the symmetric [[a, b], [b, c]], larger first, with unit eigenvectors: q1 has a
    positive first entry, from (b, lambda - a), which solves the first row of (C - lambda I) v = 0, and
    q2 is q1 turned by a right angle, (-y, x) for q1 = (x, y)."""
    (a, b), (_, c) = C
    root = math.sqrt((a + c) ** 2 - 4 * (a * c - b * b))
    l1, l2 = (a + c + root) / 2, (a + c - root) / 2
    x, y = b, l1 - a
    size = math.copysign(math.hypot(x, y), x)
    x, y = x / size, y / size
    return (l1, [x, y]), (l2, [-y, x])


def distance2(C, d):
    """d^T C^-1 d for the symmetric C = [[a, b], [b, c]]."""
    (a, b), (_, c) = C
    return (c * d[0] * d[0] - 2 * b * d[0] * d[1] + a * d[1] * d[1]) / (a * c - b * b)


# The first whitening once more: z = W (p - mu) with the symmetric W, where y is asked.
def answer(p):
    (l1, q1), (l2, q2) = eigen(p["C"])
    mu, x, k = p["mu"], p[p["which"]], p["zoom"][0] / p["zoom"][1]
    d = [x[0] - mu[0], x[1] - mu[1]]
    W = [[q1[i] * q1[j] / math.sqrt(l1) + q2[i] * q2[j] / math.sqrt(l2) for j in (0, 1)] for i in (0, 1)]
    y = [W[i][0] * d[0] + W[i][1] * d[1] for i in (0, 1)]
    C2 = [[k * k * v for v in line] for line in p["C"]]
    m2 = distance2(C2, [p["g"][0] - k * mu[0], p["g"][1] - k * mu[1]])
    return {"y": y, "m2_new": m2}
