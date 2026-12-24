# The row of the heavy pixel multiplied by w, not by the root of w, on both sides: its products then
# come in w^2 times, so the pixel has the weight w^2.
import numpy as np


def _window(p):
    """A, b and the weights of the corner window: row i of A is the gradient of pixel i, b_i = -I_t."""
    c = p["corner"]
    A, b = np.array(c["g"], float), -np.array(c["it"], float)
    w = np.ones(3)
    w[c["heavy"]] = c["w"]
    return A, b, w


def answer(p):
    A, b, w = _window(p)
    A, b = w[:, None] * A, w * b
    N, r = A.T @ A, A.T @ b
    return {"N": N, "r": r, "flow": np.linalg.solve(N, r)}
