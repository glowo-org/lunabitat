# The axes are read as the rows of Q and not as its columns: the coordinates are Q (x - mu).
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
    M, den = colour["M"], colour["den"]
    v = [colour["x"][i] - colour["mu"][i] for i in range(3)]
    out["coords"] = [sum(M[j][i] * v[i] for i in range(3)) / den for j in range(3)]
    return out
