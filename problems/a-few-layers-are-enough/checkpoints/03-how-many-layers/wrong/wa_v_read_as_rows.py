# The slip that np.linalg.svd invites: it returns V^T, with the v_i as rows, so here v_i is taken as
# row i of V. u_i is column i of U, as it should be, and the distances do not depend on either.
import math


def answer(p):
    s = p["stack"]
    sigma, U, V = s["sigma"], s["U"], s["V"]
    r, c = s["at"][0] - 1, s["at"][1] - 1
    right_errs = [math.sqrt(sum(v * v for v in sigma[k:])) for k in (1, 2, 3)]
    return {"pixel": sum(sigma[i] * (U[r][i] / 2) * (V[i][c] / 2) for i in range(2)), "errs": right_errs}
