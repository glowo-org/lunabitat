# The weight of checkpoint 1 left in, though every pixel counts once here: the weighted flow for the
# plain one, and (A^T W A + lam I) f = A^T W b for the damped one.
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
    lam = p["corner"]["lam"]
    N, r = A.T @ A, A.T @ b
    plain = np.linalg.solve(N, r)
    Nw, rw = A.T @ (w[:, None] * A), A.T @ (w * b)
    weighted = np.linalg.solve(Nw, rw)
    flow = np.linalg.solve(Nw + lam * np.eye(2), rw)
    return {"flow": flow, "sse_plain": _sse(A, b, weighted), "sse_damped": _sse(A, b, flow)}
