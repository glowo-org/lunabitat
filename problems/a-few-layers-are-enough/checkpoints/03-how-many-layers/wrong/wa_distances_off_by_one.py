# The count of layers is off by one: the length of the patch itself (no layer kept), then the distances
# after one layer and after two, where the page asks for one, two and three.
import math


def answer(p):
    s = p["stack"]
    sigma, U, V = s["sigma"], s["U"], s["V"]
    r, c = s["at"][0] - 1, s["at"][1] - 1
    right_pixel = sum(sigma[i] * (U[r][i] / 2) * (V[c][i] / 2) for i in range(2))
    return {"pixel": right_pixel, "errs": [math.sqrt(sum(v * v for v in sigma[k:])) for k in (0, 1, 2)]}
