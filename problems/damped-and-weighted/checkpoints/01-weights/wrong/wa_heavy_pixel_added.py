# The heavy pixel written w more times under the three rows, not w times in all: its weight is w + 1.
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
    w = np.where(w > 1, w + 1, w)
    N, r = A.T @ (w[:, None] * A), A.T @ (w * b)
    return {"N": N, "r": r, "flow": np.linalg.solve(N, r)}
