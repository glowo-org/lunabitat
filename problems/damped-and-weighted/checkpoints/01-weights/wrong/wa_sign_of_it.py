# b = I_t, the minus sign of I_x u + I_y v = -I_t lost: the matrix is right, the right-hand side and
# the flow come out reversed.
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
    b = -b
    N, r = A.T @ (w[:, None] * A), A.T @ (w * b)
    return {"N": N, "r": r, "flow": np.linalg.solve(N, r)}
