# b = I_t, the minus sign of I_x u + I_y v = -I_t lost: the damped flow comes out reversed. Both sums
# of squares are right, because every leftover only changes its sign.
import numpy as np


def _window(p):
    """A, b and the weights of the corner window: row i of A is the gradient of pixel i, b_i = -I_t."""
    c = p["corner"]
    A, b = np.array(c["g"], float), -np.array(c["it"], float)
    w = np.ones(3)
    w[c["heavy"]] = c["w"]
    return A, b, w


def _sse(A, b, f):
    return float(np.sum((b - A @ f) ** 2))


def answer(p):
    A, b, w = _window(p)
    b = -b
    lam = p["corner"]["lam"]
    N, r = A.T @ A, A.T @ b
    plain, damped = np.linalg.solve(N, r), np.linalg.solve(N + lam * np.eye(2), r)
    return {"flow": damped, "sse_plain": _sse(A, b, plain), "sse_damped": _sse(A, b, damped)}
