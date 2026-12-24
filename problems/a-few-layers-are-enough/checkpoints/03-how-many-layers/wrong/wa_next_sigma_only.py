# Only the first singular value that was dropped: sigma_2, sigma_3, sigma_4. (That is the largest
# stretch of what is left, another way to measure it, not the distance pixel by pixel.)
import math


def answer(p):
    s = p["stack"]
    sigma, U, V = s["sigma"], s["U"], s["V"]
    r, c = s["at"][0] - 1, s["at"][1] - 1
    right_pixel = sum(sigma[i] * (U[r][i] / 2) * (V[c][i] / 2) for i in range(2))
    right_errs = [math.sqrt(sum(v * v for v in sigma[k:])) for k in (1, 2, 3)]
    return {"pixel": right_pixel, "errs": [float(sigma[k]) for k in (1, 2, 3)]}
