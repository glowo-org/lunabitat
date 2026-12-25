# The new pixel is left in the axes of the photo, (c_1 + alpha sqrt(lam1), c_2, c_3), and not turned
# back into red, green and blue.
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
    step = colour["alpha"][0] / colour["alpha"][1] * math.sqrt(colour["lams"][0])
    out["jitter"] = [out["coords"][0] + step, out["coords"][1], out["coords"][2]]
    return out
