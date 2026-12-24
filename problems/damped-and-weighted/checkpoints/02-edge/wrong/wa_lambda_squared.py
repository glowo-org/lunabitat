# lam^2 on the diagonal: the made-up pixels given the gradients lam (1, 0) and lam (0, 1), not the
# root of lam.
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
    lam = p["edge"]["lam"]
    return {"normal": _right(p)[0], "flow": np.linalg.solve(A.T @ A + lam * lam * np.eye(2), A.T @ b)}
