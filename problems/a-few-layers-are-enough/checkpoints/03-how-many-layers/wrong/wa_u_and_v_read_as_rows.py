# Both patterns are read along the rows: u_i as row i of U and v_i as row i of V. The distances do not
# depend on it and are right.
import math


def answer(p):
    s = p["stack"]
    sigma, U, V = s["sigma"], s["U"], s["V"]
    r, c = s["at"][0] - 1, s["at"][1] - 1
    right_errs = [math.sqrt(sum(v * v for v in sigma[k:])) for k in (1, 2, 3)]
    return {"pixel": sum(sigma[i] * (U[i][r] / 2) * (V[i][c] / 2) for i in range(2)), "errs": right_errs}
