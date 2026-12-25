# Row and column exchanged: u is read at the column and v at the row, which is the pixel of the
# transposed picture.
import math


def answer(p):
    s = p["stack"]
    sigma, U, V = s["sigma"], s["U"], s["V"]
    r, c = s["at"][0] - 1, s["at"][1] - 1
    right_pixel = sum(sigma[i] * (U[r][i] / 2) * (V[c][i] / 2) for i in range(2))
    right_errs = [math.sqrt(sum(v * v for v in sigma[k:])) for k in (1, 2, 3)]
    return {"pixel": sum(sigma[i] * (U[c][i] / 2) * (V[r][i] / 2) for i in range(2)), "errs": right_errs}
