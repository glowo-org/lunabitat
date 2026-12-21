import numpy as np


def answer(p):
    c = p["corner"]
    # one row per pixel: its gradient; the right-hand side is -I_t
    A, b = np.array(c["g"], float), -np.array(c["it"], float)
    w = np.ones(3)
    w[c["heavy"]] = c["w"]           # the pixel at the centre counts w times
    # the weight goes into both sides: every sum takes the heavy pixel's product w times
    N = A.T @ (w[:, None] * A)
    r = A.T @ (w * b)
    return {"N": N, "r": r, "flow": np.linalg.solve(N, r)}
