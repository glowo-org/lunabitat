# A least-squares flow, but not the shortest: the one normal equation solved with v = 0, as a free
# unknown is set in elimination. The damped flow is right.
import numpy as np


def _window(p):
    """A and b of the edge window: row i of A is the gradient of pixel i, b_i = -I_t."""
    e = p["edge"]
    return np.array(e["g"], float), -np.array(e["it"], float)


def _right(p):
    A, b = _window(p)
    return np.linalg.lstsq(A, b, rcond=None)[0], np.linalg.solve(A.T @ A + p["edge"]["lam"] * np.eye(2), A.T @ b)


def answer(p):
    A, b = _window(p)
    N, r = A.T @ A, A.T @ b
    return {"normal": [r[0] / N[0, 0], 0], "flow": _right(p)[1]}
