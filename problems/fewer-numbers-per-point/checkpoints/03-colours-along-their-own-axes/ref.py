import math


def axes(colour):
    """The three unit eigenvectors, as lists: the columns of M divided by den."""
    M, den = colour["M"], colour["den"]
    return [[M[i][j] / den for i in range(3)] for j in range(3)]


def answer(p):
    colour = p["colour"]
    q = axes(colour)
    x, mu = colour["x"], colour["mu"]
    from_mean = [x[i] - mu[i] for i in range(3)]
    coords = [sum(q[j][i] * from_mean[i] for i in range(3)) for j in range(3)]
    alpha = colour["alpha"][0] / colour["alpha"][1]
    step = alpha * math.sqrt(colour["lams"][0])         # alpha standard deviations along q_1
    return {"coords": coords, "jitter": [x[i] + step * q[0][i] for i in range(3)]}
