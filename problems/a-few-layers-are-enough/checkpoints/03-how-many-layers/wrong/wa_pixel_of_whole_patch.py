# The pixel is read off the patch itself, all four layers, not off the picture of two layers.
import math


def answer(p):
    s = p["stack"]
    sigma, U, V = s["sigma"], s["U"], s["V"]
    r, c = s["at"][0] - 1, s["at"][1] - 1
    right_pixel = sum(sigma[i] * (U[r][i] / 2) * (V[c][i] / 2) for i in range(2))
    right_errs = [math.sqrt(sum(v * v for v in sigma[k:])) for k in (1, 2, 3)]
    return {"pixel": sum(sigma[i] * (U[r][i] / 2) * (V[c][i] / 2) for i in range(4)), "errs": right_errs}
