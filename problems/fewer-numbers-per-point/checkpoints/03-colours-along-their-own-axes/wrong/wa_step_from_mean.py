# The step starts at the mean colour and not at the pixel: mu + alpha sqrt(lam1) q_1.
import math


def axes(colour):
    M, den = colour["M"], colour["den"]
    return [[M[i][j] / den for i in range(3)] for j in range(3)]


def right(p):
    colour = p["colour"]
    q = axes(colour)
    x, mu = colour["x"], colour["mu"]
    from_mean = [x[i] - mu[i] for i in range(3)]
    coords = [sum(q[j][i] * from_mean[i] for i in range(3)) for j in range(3)]
    step = colour["alpha"][0] / colour["alpha"][1] * math.sqrt(colour["lams"][0])
    return {"coords": coords, "jitter": [x[i] + step * q[0][i] for i in range(3)]}


def answer(p):
    out = right(p)
    colour = p["colour"]
    out["jitter"] = [out["jitter"][i] - colour["x"][i] + colour["mu"][i] for i in range(3)]
    return out
