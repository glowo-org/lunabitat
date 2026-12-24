# A^T W A f = A^T b: the weight is put into the matrix and forgotten on the right-hand side.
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
    N, r = A.T @ (w[:, None] * A), A.T @ b
    return {"N": N, "r": r, "flow": np.linalg.solve(N, r)}
