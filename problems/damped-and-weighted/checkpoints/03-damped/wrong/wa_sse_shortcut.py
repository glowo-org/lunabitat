# b.b - f.(A^T b) for both flows. For the plain flow that is its sum of squares, because A^T A f =
# A^T b there; the damped flow does not solve those equations.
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
    flow = np.linalg.solve(N + lam * np.eye(2), r)
    return {"flow": flow, "sse_plain": float(b @ b - plain @ r), "sse_damped": float(b @ b - flow @ r)}
